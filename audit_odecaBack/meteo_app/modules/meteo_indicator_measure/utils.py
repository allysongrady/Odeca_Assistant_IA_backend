"""
    Author: Generated
    description: Utilitaires pour les mesures d'indicateurs météo
    Date: 2026-02-15
"""
from django.db.models import Avg, Sum, Count, Q
from datetime import timedelta
from django.utils import timezone


def calculate_rain_intensity(rain_mm):
    """
    Calcule l'intensité de la pluie en fonction de la quantité
    
    Args:
        rain_mm: Quantité de pluie en millimètres
    
    Returns:
        str: Intensité (FAIBLE, MODEREE, FORTE, TRES_FORTE)
    """
    if rain_mm is None or rain_mm <= 0:
        return "NULLE"
    elif rain_mm < 2.5:
        return "FAIBLE"
    elif rain_mm < 10:
        return "MODEREE"
    elif rain_mm < 50:
        return "FORTE"
    else:
        return "TRES_FORTE"


def calculate_impact_severity(measure):
    """
    Calcule la sévérité de l'impact d'une mesure
    
    Args:
        measure: Instance de MeteoIndicatorMeasure
    
    Returns:
        dict: Score de sévérité et niveau
    """
    score = 0
    
    # Impact sur les ménages
    if measure.householdsaffected:
        score += measure.householdsaffected * 1
    
    # Personnes déplacées
    if measure.peopledisplaced:
        score += measure.peopledisplaced * 2
    
    # Blessés
    if measure.injured:
        score += measure.injured * 5
    
    # Décès
    if measure.deaths:
        score += measure.deaths * 10
    
    # Infrastructure
    if measure.waterreacheshouses:
        score += 10
    if measure.roadcut:
        score += 15
    
    # Déterminer le niveau
    if score == 0:
        level = "AUCUN"
    elif score < 10:
        level = "FAIBLE"
    elif score < 50:
        level = "MODERE"
    elif score < 100:
        level = "ELEVE"
    else:
        level = "CRITIQUE"
    
    return {
        'score': score,
        'level': level
    }


def get_measures_summary(queryset, days=7):
    """
    Génère un résumé des mesures pour une période donnée
    
    Args:
        queryset: QuerySet de mesures
        days: Nombre de jours à analyser
    
    Returns:
        dict: Résumé des statistiques
    """
    start_date = timezone.now() - timedelta(days=days)
    filtered_queryset = queryset.filter(measured_at__gte=start_date)
    
    summary = {
        'period_days': days,
        'total_measures': filtered_queryset.count(),
        'rain_stats': filtered_queryset.aggregate(
            avg_rain_1h=Avg('rain1hmm'),
            max_rain_1h=Avg('rain1hmm'),
            avg_rain_3h=Avg('rain3hmm'),
            max_rain_3h=Avg('rain3hmm'),
        ),
        'impact_stats': filtered_queryset.aggregate(
            total_households=Sum('householdsaffected'),
            total_displaced=Sum('peopledisplaced'),
            total_injured=Sum('injured'),
            total_deaths=Sum('deaths'),
        ),
        'validation_stats': {
            'validated': filtered_queryset.filter(localauthorityvalidated=True).count(),
            'pending': filtered_queryset.filter(
                Q(localauthorityvalidated=False) | Q(localauthorityvalidated__isnull=True)
            ).count(),
        },
        'location_stats': filtered_queryset.values('province_id').annotate(
            count=Count('id')
        ).order_by('-count')[:5]
    }
    
    return summary


def validate_coordinates(latitude, longitude):
    """
    Valide les coordonnées GPS
    
    Args:
        latitude: Latitude
        longitude: Longitude
    
    Returns:
        tuple: (is_valid, error_message)
    """
    if latitude is None or longitude is None:
        return True, None
    
    if not -90 <= latitude <= 90:
        return False, "La latitude doit être entre -90 et 90"
    
    if not -180 <= longitude <= 180:
        return False, "La longitude doit être entre -180 et 180"
    
    return True, None


def format_measure_for_export(measure):
    """
    Formate une mesure pour l'export (CSV, Excel, etc.)
    
    Args:
        measure: Instance de MeteoIndicatorMeasure
    
    Returns:
        dict: Données formatées
    """
    impact_severity = calculate_impact_severity(measure)
    
    return {
        'ID': measure.id,
        'Date de mesure': measure.measured_at.strftime('%Y-%m-%d %H:%M:%S') if measure.measured_at else '',
        'Province': measure.province_id,
        'Commune': measure.commune_id,
        'Latitude': measure.latitude,
        'Longitude': measure.longitude,
        'Qualité': measure.quality,
        'Pluie 1h (mm)': measure.rain1hmm,
        'Intensité pluie 1h': measure.rain1hintensity or calculate_rain_intensity(measure.rain1hmm),
        'Pluie 3h (mm)': measure.rain3hmm,
        'Vent': measure.wind,
        'Niveau d\'eau': measure.waterlevelclass,
        'Ménages affectés': measure.householdsaffected or 0,
        'Personnes déplacées': measure.peopledisplaced or 0,
        'Blessés': measure.injured or 0,
        'Décès': measure.deaths or 0,
        'Sévérité impact': impact_severity['level'],
        'Score impact': impact_severity['score'],
        'Eau atteint maisons': 'Oui' if measure.waterreacheshouses else 'Non',
        'Route coupée': 'Oui' if measure.roadcut else 'Non',
        'Observateur': measure.observername,
        'Organisation': measure.observerorg,
        'Validé': 'Oui' if measure.localauthorityvalidated else 'Non',
        'Autorité': measure.authorityname or '',
        'A des photos': 'Oui' if (measure.photo1 or measure.photo2) else 'Non',
        'Commentaire météo': measure.meteocomment or '',
        'Commentaire hydro': measure.hydrocomment or '',
        'Commentaire impact': measure.impactcomment or '',
    }


def get_alert_level(measure):
    """
    Détermine le niveau d'alerte basé sur la mesure
    
    Args:
        measure: Instance de MeteoIndicatorMeasure
    
    Returns:
        str: Niveau d'alerte (VERT, JAUNE, ORANGE, ROUGE)
    """
    alert_score = 0
    
    # Pluie
    if measure.rain1hmm:
        if measure.rain1hmm > 50:
            alert_score += 3
        elif measure.rain1hmm > 25:
            alert_score += 2
        elif measure.rain1hmm > 10:
            alert_score += 1
    
    # Impact
    impact_severity = calculate_impact_severity(measure)
    if impact_severity['level'] == 'CRITIQUE':
        alert_score += 3
    elif impact_severity['level'] == 'ELEVE':
        alert_score += 2
    elif impact_severity['level'] == 'MODERE':
        alert_score += 1
    
    # Inondations
    if measure.waterreacheshouses:
        alert_score += 2
    if measure.roadcut:
        alert_score += 1
    
    # Déterminer le niveau
    if alert_score >= 6:
        return "ROUGE"
    elif alert_score >= 4:
        return "ORANGE"
    elif alert_score >= 2:
        return "JAUNE"
    else:
        return "VERT"


def bulk_validate_measures(measure_ids, authority_name):
    """
    Valide plusieurs mesures en une seule opération
    
    Args:
        measure_ids: Liste des IDs de mesures
        authority_name: Nom de l'autorité validante
    
    Returns:
        int: Nombre de mesures validées
    """
    from .models import MeteoIndicatorMeasure
    
    updated = MeteoIndicatorMeasure.objects.filter(
        id__in=measure_ids
    ).update(
        localauthorityvalidated=True,
        authorityname=authority_name
    )
    
    return updated
