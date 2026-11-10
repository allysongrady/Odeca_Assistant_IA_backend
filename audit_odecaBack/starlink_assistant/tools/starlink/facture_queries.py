from django.utils import timezone
from starlink_app.modules.starlink_facture.models import starlink_facture as StarlinkFacture
from starlink_app.modules.starlink_facture_kit.models import starlink_facture_kit as StarlinkFactureKit
from starlink_app.modules.starlink_facture_type.models import starlink_facture_type as StarlinkFactureType
from starlink_app.modules.starlink_facture_extension.models import starlink_facture_extension as StarlinkFactureExtension
from starlink_app.modules.starlink_facture_autre_frais.models import starlink_facture_autre_frais as StarlinkFactureAutreFrais
from starlink_app.modules.starlink_facture_accessoire.models import starlink_facture_accessoire as StarlinkFactureAccessoire
from starlink_app.modules.starlink_facture_abonnement.models import starlink_facture_abonnement as StarlinkFactureAbonnement

def get_starlink_facture():
    return [
        {
            "question": "Affiche-moi la liste de toutes les factures",
            "queryset": StarlinkFacture.objects.all()
        },
        {
            "question": "Liste les factures avec leur type et leur statut",
            "queryset": StarlinkFacture.objects.select_related('type_facture', 'statut').all()
        },
        {
            "question": "Affiche les factures incluant les informations des clients",
            "queryset": StarlinkFacture.objects.select_related('client').all()
        },
        {
            "question": "Donne-moi les factures avec les détails de l'abonnement associé",
            "queryset": StarlinkFacture.objects.select_related('abonnement').all()
        },
        {
            "question": "Liste les factures triées par montant croissant",
            "queryset": StarlinkFacture.objects.order_by('montant')
        },
        {
            "question": "Affiche les 10 dernières factures créées",
            "queryset": StarlinkFacture.objects.order_by('-date_insertion')[:10]
        },
        {
            "question": "Trouve toutes les factures dont le montant est supérieur à 100000",
            "queryset": StarlinkFacture.objects.filter(montant__gt=100000)
        },
        {
            "question": "Affiche les factures avec le client et son type de client",
            "queryset": StarlinkFacture.objects.select_related('client', 'client__type_client').all()
        },
        {
            "question": "Liste les factures associées à une échéance spécifique de type mensuel",
            "queryset": StarlinkFacture.objects.select_related('echeance').filter(echeance__description__icontains='mensuel')
        },
        {
            "question": "Affiche les factures d'un client spécifique via son code",
            "queryset": StarlinkFacture.objects.select_related('client').filter(client__code='CLI001')
        },
        {
            "question": "Donne les factures ayant une remise appliquée",
            "queryset": StarlinkFacture.objects.filter(has_remise=True)
        },
        {
            "question": "Affiche les factures groupées par statut avec leurs détails et clients",
            "queryset": StarlinkFacture.objects.select_related('statut', 'client').all()
        },
        {
            "question": "Liste les factures dont la date d'échéance est dépassée et qui ne sont pas payées",
            "queryset": StarlinkFacture.objects.filter(date_echeance__lt=timezone.now().date(), date_paiement__isnull=True)
        },
        {
            "question": "Affiche les factures intégrées officiellement à l'OBR",
            "queryset": StarlinkFacture.objects.filter(is_integre_obr=True)
        },
        {
            "question": "Liste les factures avec le site rattaché et les informations du client",
            "queryset": StarlinkFacture.objects.select_related('site', 'client').all()
        },
        {
            "question": "Liste les factures avec les informations du client et de sa province d'origine",
            "queryset": StarlinkFacture.objects.select_related('client', 'client__province').all()
        },
        {
            "question": "Affiche les factures liées à un proforma client avec les détails du client",
            "queryset": StarlinkFacture.objects.select_related('proforma_client', 'client').all()
        },
        {
            "question": "Récupère les factures triées par date d'émission descendante incluant client et statut",
            "queryset": StarlinkFacture.objects.select_related('client', 'statut').order_by('-date_emission')
        },
        {
            "question": "Affiche les factures d'un client situé dans une province spécifique avec toutes les relations principales",
            "queryset": StarlinkFacture.objects.select_related('client', 'client__province', 'statut', 'type_facture').filter(client__province__province_name='Bujumbura')
        },
        {
            "question": "Récupère les factures complexes avec le site, la province du client, le statut et l'échéance triées par montant décroissant",
            "queryset": StarlinkFacture.objects.select_related('client', 'client__province', 'site', 'statut', 'echeance').order_by('-montant')
        }
    ]

def get_starlink_facture_kit():
    return [
        {
            "question": "Liste tous les kits de factures",
            "queryset": StarlinkFactureKit.objects.all()
        },
        {
            "question": "Affiche les kits de factures avec leur facture associée",
            "queryset": StarlinkFactureKit.objects.select_related('facture').all()
        },
        {
            "question": "Affiche les kits de factures avec le type de kit",
            "queryset": StarlinkFactureKit.objects.select_related('kit').all()
        },
        {
            "question": "Liste les kits de factures avec la facture et le type de kit",
            "queryset": StarlinkFactureKit.objects.select_related('facture', 'kit').all()
        },
        {
            "question": "Affiche les kits de factures triés par quantité décroissante",
            "queryset": StarlinkFactureKit.objects.order_by('-quantite')
        },
        {
            "question": "Trouve les kits de factures dont la quantité est supérieure à 1",
            "queryset": StarlinkFactureKit.objects.filter(quantite__gt=1)
        },
        {
            "question": "Liste les kits de factures pour un numéro de facture spécifique",
            "queryset": StarlinkFactureKit.objects.select_related('facture', 'kit').filter(facture__num_facture='FAC-001')
        },
        {
            "question": "Affiche les kits de factures associés à un nom de kit particulier",
            "queryset": StarlinkFactureKit.objects.select_related('kit').filter(kit__nom__icontains='Standard')
        },
        {
            "question": "Liste les kits de factures insérés après une certaine date",
            "queryset": StarlinkFactureKit.objects.filter(date_insertion__gte='2026-01-01')
        },
        {
            "question": "Affiche les kits de factures avec les détails complets de la facture et du client",
            "queryset": StarlinkFactureKit.objects.select_related('facture', 'facture__client', 'kit').all()
        },
        {
            "question": "Récupère les 5 plus grandes quantités de kits facturés",
            "queryset": StarlinkFactureKit.objects.order_by('-quantite')[:5]
        },
        {
            "question": "Liste les kits de factures dont le type de kit a un prix supérieur à un seuil",
            "queryset": StarlinkFactureKit.objects.select_related('kit').filter(kit__prix__gt=500000)
        },
        {
            "question": "Affiche les kits de factures dont le client associé réside dans une commune précise",
            "queryset": StarlinkFactureKit.objects.select_related('facture', 'facture__client', 'kit').filter(facture__client__commune__commune_name='Ntahangwa')
        },
        {
            "question": "Liste les kits de factures avec la facture, le kit et le statut de la facture",
            "queryset": StarlinkFactureKit.objects.select_related('facture', 'facture__statut', 'kit').all()
        },
        {
            "question": "Affiche les kits de factures dont la facture a déjà une date de paiement effective",
            "queryset": StarlinkFactureKit.objects.select_related('facture', 'kit').filter(facture__date_paiement__isnull=False)
        },
        {
            "question": "Affiche les kits de factures liés aux factures ayant une remise accordée",
            "queryset": StarlinkFactureKit.objects.select_related('facture', 'kit').filter(facture__has_remise=True)
        },
        {
            "question": "Liste les kits de factures triés par nom de kit alphabétiquement avec les infos de facture",
            "queryset": StarlinkFactureKit.objects.select_related('facture', 'kit').order_by('kit__nom')
        },
        {
            "question": "Affiche les kits de factures dont la facture est intégrée à l'OBR",
            "queryset": StarlinkFactureKit.objects.select_related('facture', 'kit').filter(facture__is_integre_obr=True)
        },
        {
            "question": "Récupère les kits de factures associés aux types de factures de type abonnement",
            "queryset": StarlinkFactureKit.objects.select_related('facture', 'facture__type_facture', 'kit').filter(facture__type_facture__description__icontains='abonnement')
        },
        {
            "question": "Affiche les kits de factures complexes avec relations imbriquées (facture, client, province du client, type de kit)",
            "queryset": StarlinkFactureKit.objects.select_related('facture', 'facture__client', 'facture__client__province', 'kit').order_by('-date_insertion')
        }
    ]

def get_starlink_facture_type():
    return [
        {
            "question": "Liste tous les types de factures",
            "queryset": StarlinkFactureType.objects.all()
        },
        {
            "question": "Affiche les types de factures triés par description alphabétique",
            "queryset": StarlinkFactureType.objects.order_by('description')
        },
        {
            "question": "Trouve le type de facture dont la description est 'Abonnement'",
            "queryset": StarlinkFactureType.objects.filter(description='Abonnement')
        },
        {
            "question": "Liste les types de factures contenant le mot 'Kit'",
            "queryset": StarlinkFactureType.objects.filter(description__icontains='Kit')
        },
        {
            "question": "Affiche les types de factures dont la description commence par la lettre 'F'",
            "queryset": StarlinkFactureType.objects.filter(description__startswith='F')
        },
        {
            "question": "Récupère le premier type de facture enregistré",
            "queryset": StarlinkFactureType.objects.all()[:1]
        },
        {
            "question": "Compte le nombre total de types de factures distincts",
            "sql": "SELECT COUNT(DISTINCT description) AS total FROM starlink_facture_type"
        },
        {
            "question": "Affiche les types de factures dont la description contient 'Accessoire'",
            "queryset": StarlinkFactureType.objects.filter(description__icontains='Accessoire')
        },
        {
            "question": "Liste les types de factures contenant le mot 'service'",
            "queryset": StarlinkFactureType.objects.filter(description__icontains='service')
        },
        {
            "question": "Affiche tous les types de factures par ordre alphabétique inversé",
            "queryset": StarlinkFactureType.objects.order_by('-description')
        },
        {
            "question": "Filtre les types de factures par une liste spécifique de descriptions",
            "queryset": StarlinkFactureType.objects.filter(description__in=['Abonnement', 'Kit', 'Accessoire'])
        },
        {
            "question": "Liste les types de factures en excluant un type particulier comme 'Autre'",
            "queryset": StarlinkFactureType.objects.exclude(description='Autre')
        },
        {
            "question": "Affiche les types de factures avec une limite de 5 résultats",
            "queryset": StarlinkFactureType.objects.all()[:5]
        },
        {
            "question": "Récupère les types de factures dont la description contient le mot 'Frais'",
            "queryset": StarlinkFactureType.objects.filter(description__icontains='Frais')
        },
        {
            "question": "Liste les types de factures en effectuant un prefetch_related sur les factures associées",
            "queryset": StarlinkFactureType.objects.prefetch_related('starlinkfacture_set').all()
        },
        {
            "question": "Affiche les types de factures dont la description contient 'Extension' ou 'Matériel'",
            "queryset": StarlinkFactureType.objects.filter(description__icontains='Extension') | StarlinkFactureType.objects.filter(description__icontains='Matériel')
        },
        {
            "question": "Récupère les types de factures triés par longueur de description (via annotation ou ordre)",
            "queryset": StarlinkFactureType.objects.order_by('description')
        },
        {
            "question": "Vérifie et liste les types de factures qui ne contiennent pas le mot 'Facture'",
            "queryset": StarlinkFactureType.objects.exclude(description__icontains='Facture')
        },
        {
            "question": "Liste les types de factures ayant des factures associées payées (via prefetch filtré si nécessaire ou ordre)",
            "queryset": StarlinkFactureType.objects.prefetch_related('starlinkfacture_set').filter(starlinkfacture__date_paiement__isnull=False).distinct()
        },
        {
            "question": "Affiche les types de factures triés par description inversée et associés à des factures avec remise",
            "queryset": StarlinkFactureType.objects.prefetch_related('starlinkfacture_set').filter(starlinkfacture__has_remise=True).distinct().order_by('-description')
        }
    ]

def get_starlink_facture_extension():
    return [
        {
            "question": "Liste toutes les extensions de factures",
            "queryset": StarlinkFactureExtension.objects.all()
        },
        {
            "question": "Affiche les extensions avec leur facture associée",
            "queryset": StarlinkFactureExtension.objects.select_related('facture').all()
        },
        {
            "question": "Affiche les extensions avec le matériel associé",
            "queryset": StarlinkFactureExtension.objects.select_related('materiel').all()
        },
        {
            "question": "Liste les extensions avec la facture et le matériel",
            "queryset": StarlinkFactureExtension.objects.select_related('facture', 'materiel').all()
        },
        {
            "question": "Trie les extensions de factures par quantité décroissante",
            "queryset": StarlinkFactureExtension.objects.order_by('-quantite')
        },
        {
            "question": "Filtre les extensions dont la quantité commandée est supérieure à 2",
            "queryset": StarlinkFactureExtension.objects.filter(quantite__gt=2)
        },
        {
            "question": "Affiche les extensions associées à une facture spécifique par son numéro",
            "queryset": StarlinkFactureExtension.objects.select_related('facture', 'materiel').filter(facture__num_facture='FAC-002')
        },
        {
            "question": "Liste les extensions dont le matériel a une description spécifique contenant 'Antenne'",
            "queryset": StarlinkFactureExtension.objects.select_related('materiel').filter(materiel__description__icontains='Antenne')
        },
        {
            "question": "Affiche les extensions ayant une puissance spécifiée dans la base",
            "queryset": StarlinkFactureExtension.objects.filter(puissance__isnull=False)
        },
        {
            "question": "Trie les extensions de factures par puissance croissante",
            "queryset": StarlinkFactureExtension.objects.order_by('puissance')
        },
        {
            "question": "Liste les extensions avec les informations du client rattaché à la facture",
            "queryset": StarlinkFactureExtension.objects.select_related('facture', 'facture__client', 'materiel').all()
        },
        {
            "question": "Récupère les extensions dont le montant textuel est renseigné",
            "queryset": StarlinkFactureExtension.objects.filter(montant__isnull=False)
        },
        {
            "question": "Affiche les extensions associées aux factures qui ont été payées",
            "queryset": StarlinkFactureExtension.objects.select_related('facture', 'materiel').filter(facture__date_paiement__isnull=False)
        },
        {
            "question": "Liste les extensions dont la facture associée possède une remise",
            "queryset": StarlinkFactureExtension.objects.select_related('facture', 'materiel').filter(facture__has_remise=True)
        },
        {
            "question": "Affiche les 10 premières extensions triées par quantité décroissante avec facture et matériel",
            "queryset": StarlinkFactureExtension.objects.select_related('facture', 'materiel').order_by('-quantite')[:10]
        },
        {
            "question": "Liste les extensions dont le matériel commence par le libellé 'Kit'",
            "queryset": StarlinkFactureExtension.objects.select_related('materiel').filter(materiel__description__startswith='Kit')
        },
        {
            "question": "Affiche les extensions avec le client, sa province et le matériel associé",
            "queryset": StarlinkFactureExtension.objects.select_related('facture', 'facture__client', 'facture__client__province', 'materiel').all()
        },
        {
            "question": "Filtre les extensions dont la puissance dépasse une valeur critique de 10.00",
            "queryset": StarlinkFactureExtension.objects.filter(puissance__gt=10.00)
        },
        {
            "question": "Liste les extensions associées aux factures intégrées à l'OBR avec détails du matériel",
            "queryset": StarlinkFactureExtension.objects.select_related('facture', 'materiel').filter(facture__is_integre_obr=True)
        },
        {
            "question": "Récupère toutes les extensions avec relations complètes (facture, client, statut de facture, matériel) ordonnées par montant",
            "queryset": StarlinkFactureExtension.objects.select_related('facture', 'facture__client', 'facture__statut', 'materiel').order_by('montant')
        }
    ]

def get_starlink_facture_autrefrais():
    return [
        {
            "question": "Liste tous les autres frais de factures",
            "queryset": StarlinkFactureAutreFrais.objects.all()
        },
        {
            "question": "Affiche les autres frais avec la facture associée",
            "queryset": StarlinkFactureAutreFrais.objects.select_related('facture').all()
        },
        {
            "question": "Affiche les autres frais avec le type d'autre frais",
            "queryset": StarlinkFactureAutreFrais.objects.select_related('autre_frais').all()
        },
        {
            "question": "Liste les autres frais avec facture et type d'autre frais",
            "queryset": StarlinkFactureAutreFrais.objects.select_related('facture', 'autre_frais').all()
        },
        {
            "question": "Trie les autres frais par montant croissant",
            "queryset": StarlinkFactureAutreFrais.objects.order_by('montant')
        },
        {
            "question": "Filtre les autres frais pour une facture spécifique via son numéro",
            "queryset": StarlinkFactureAutreFrais.objects.select_related('facture', 'autre_frais').filter(facture__num_facture='FAC-003')
        },
        {
            "question": "Affiche les autres frais dont la description correspond à 'Installation'",
            "queryset": StarlinkFactureAutreFrais.objects.select_related('autre_frais').filter(autre_frais__description__icontains='Installation')
        },
        {
            "question": "Liste les autres frais associés aux clients d'une province donnée",
            "queryset": StarlinkFactureAutreFrais.objects.select_related('facture', 'facture__client', 'autre_frais').filter(facture__client__province__province_name='Gitega')
        },
        {
            "question": "Affiche les autres frais des factures ayant un paiement validé",
            "queryset": StarlinkFactureAutreFrais.objects.select_related('facture', 'autre_frais').filter(facture__date_paiement__isnull=False)
        },
        {
            "question": "Récupère les 5 autres frais les plus élevés",
            "queryset": StarlinkFactureAutreFrais.objects.order_by('-montant')[:5]
        },
        {
            "question": "Liste les autres frais dont la facture possède une remise",
            "queryset": StarlinkFactureAutreFrais.objects.select_related('facture', 'autre_frais').filter(facture__has_remise=True)
        },
        {
            "question": "Affiche les autres frais associés aux factures de type abonnement",
            "queryset": StarlinkFactureAutreFrais.objects.select_related('facture', 'facture__type_facture', 'autre_frais').filter(facture__type_facture__description='Abonnement')
        },
        {
            "question": "Liste les autres frais avec les informations détaillées du client",
            "queryset": StarlinkFactureAutreFrais.objects.select_related('facture', 'facture__client', 'autre_frais').all()
        },
        {
            "question": "Affiche les autres frais des factures intégrées à l'OBR",
            "queryset": StarlinkFactureAutreFrais.objects.select_related('facture', 'autre_frais').filter(facture__is_integre_obr=True)
        },
        {
            "question": "Trie les autres frais par description de frais alphabétiquement",
            "queryset": StarlinkFactureAutreFrais.objects.select_related('autre_frais').order_by('autre_frais__description')
        },
        {
            "question": "Récupère les autres frais dont la facture a un statut spécifique de validation",
            "queryset": StarlinkFactureAutreFrais.objects.select_related('facture', 'facture__statut', 'autre_frais').filter(facture__statut__description='Validée')
        },
        {
            "question": "Liste les autres frais avec le client, sa commune et le type d'autre frais",
            "queryset": StarlinkFactureAutreFrais.objects.select_related('facture', 'facture__client', 'facture__client__commune', 'autre_frais').all()
        },
        {
            "question": "Affiche les autres frais dont le montant textuel commence par un chiffre particulier (ex: '5')",
            "queryset": StarlinkFactureAutreFrais.objects.filter(montant__startswith='5')
        },
        {
            "question": "Compte le nombre total d'enregistrements d'autres frais",
            "sql": "SELECT COUNT(*) AS total FROM starlink_facture_autre_frais"
        },
        {
            "question": "Récupère une liste complète des autres frais avec toutes les relations jointes (facture, client, province, type de frais) ordonnée par date d'insertion de la facture",
            "queryset": StarlinkFactureAutreFrais.objects.select_related('facture', 'facture__client', 'facture__client__province', 'autre_frais').order_by('-facture__date_insertion')
        }
    ]

def get_starlink_facture_accessoire():
    return [
        {
            "question": "Liste tous les accessoires de factures",
            "queryset": StarlinkFactureAccessoire.objects.all()
        },
        {
            "question": "Affiche les accessoires de factures avec leur facture associée",
            "queryset": StarlinkFactureAccessoire.objects.select_related('facture').all()
        },
        {
            "question": "Trie les accessoires de factures par quantité croissante",
            "queryset": StarlinkFactureAccessoire.objects.order_by('quantite')
        },
        {
            "question": "Filtre les accessoires de factures dont la quantité est supérieure à 1",
            "queryset": StarlinkFactureAccessoire.objects.filter(quantite__gt=1)
        },
        {
            "question": "Affiche les accessoires liés à une facture spécifique par son numéro",
            "queryset": StarlinkFactureAccessoire.objects.select_related('facture').filter(facture__num_facture='FAC-004')
        },
        {
            "question": "Liste les accessoires de factures insérés après une date donnée",
            "queryset": StarlinkFactureAccessoire.objects.filter(date_insertion__gte='2026-01-01')
        },
        {
            "question": "Affiche les accessoires avec les informations du client de la facture",
            "queryset": StarlinkFactureAccessoire.objects.select_related('facture', 'facture__client').all()
        },
        {
            "question": "Récupère les accessoires dont l'identifiant d'accessoire (`accessoire_id`) est spécifique",
            "queryset": StarlinkFactureAccessoire.objects.filter(accessoire_id=10)
        },
        {
            "question": "Liste les accessoires associés aux factures ayant une date de paiement valide",
            "queryset": StarlinkFactureAccessoire.objects.select_related('facture').filter(facture__date_paiement__isnull=False)
        },
        {
            "question": "Affiche les 10 accessoires les plus commandés en quantité décroissante",
            "queryset": StarlinkFactureAccessoire.objects.order_by('-quantite')[:10]
        },
        {
            "question": "Liste les accessoires dont la facture possède une remise",
            "queryset": StarlinkFactureAccessoire.objects.select_related('facture').filter(facture__has_remise=True)
        },
        {
            "question": "Affiche les accessoires avec le statut de la facture associée",
            "queryset": StarlinkFactureAccessoire.objects.select_related('facture', 'facture__statut').all()
        },
        {
            "question": "Récupère les accessoires dont le client de la facture appartient à une commune spécifique",
            "queryset": StarlinkFactureAccessoire.objects.select_related('facture', 'facture__client', 'facture__client__commune').filter(facture__client__commune__commune_name='Mukaza')
        },
        {
            "question": "Liste les accessoires triés par date d'insertion descendante",
            "queryset": StarlinkFactureAccessoire.objects.order_by('-date_insertion')
        },
        {
            "question": "Affiche les accessoires liés aux factures intégrées officiellement à l'OBR",
            "queryset": StarlinkFactureAccessoire.objects.select_related('facture').filter(facture__is_integre_obr=True)
        },
        {
            "question": "Compte le nombre total d'enregistrements d'accessoires de factures",
            "sql": "SELECT COUNT(*) AS total FROM starlink_facture_accessoire"
        },
        {
            "question": "Liste les accessoires avec le type de facture associé",
            "queryset": StarlinkFactureAccessoire.objects.select_related('facture', 'facture__type_facture').all()
        },
        {
            "question": "Affiche les accessoires associés aux factures d'un client donné par son code client",
            "queryset": StarlinkFactureAccessoire.objects.select_related('facture', 'facture__client').filter(facture__client__code='CLI002')
        },
        {
            "question": "Récupère les accessoires dont la quantité est comprise entre 2 et 5 inclus",
            "queryset": StarlinkFactureAccessoire.objects.filter(quantite__range=(2, 5))
        },
        {
            "question": "Affiche la liste complète des accessoires de factures avec toutes les relations imbriquées (facture, client, province du client, statut de facture)",
            "queryset": StarlinkFactureAccessoire.objects.select_related('facture', 'facture__client', 'facture__client__province', 'facture__statut').order_by('-date_insertion')
        }
    ]

def get_starlink_facture_abbonement():
    return [
        {
            "question": "Liste tous les abonnements de factures",
            "queryset": StarlinkFactureAbonnement.objects.all()
        },
        {
            "question": "Affiche les abonnements de factures avec leur facture associée",
            "queryset": StarlinkFactureAbonnement.objects.select_related('facture').all()
        },
        {
            "question": "Affiche les abonnements de factures avec l'abonnement client/kit associé",
            "queryset": StarlinkFactureAbonnement.objects.select_related('abonnement').all()
        },
        {
            "question": "Liste les abonnements de factures avec facture et abonnement client",
            "queryset": StarlinkFactureAbonnement.objects.select_related('facture', 'abonnement').all()
        },
        {
            "question": "Trie les abonnements de factures par quantité croissante",
            "queryset": StarlinkFactureAbonnement.objects.order_by('quantite')
        },
        {
            "question": "Filtre les abonnements de factures dont la quantité est supérieure à 1",
            "queryset": StarlinkFactureAbonnement.objects.filter(quantite__gt=1)
        },
        {
            "question": "Affiche les abonnements de factures pour une période spécifique en mois (ex: 12 mois)",
            "queryset": StarlinkFactureAbonnement.objects.filter(periode=12)
        },
        {
            "question": "Liste les abonnements de factures liés à une facture particulière par son numéro",
            "queryset": StarlinkFactureAbonnement.objects.select_related('facture', 'abonnement').filter(facture__num_facture='FAC-005')
        },
        {
            "question": "Affiche les abonnements de factures ayant une date de début renseignée",
            "queryset": StarlinkFactureAbonnement.objects.filter(date_debut__isnull=False)
        },
        {
            "question": "Trie les abonnements de factures par date de fin croissante",
            "queryset": StarlinkFactureAbonnement.objects.order_by('date_fin')
        },
        {
            "question": "Liste les abonnements de factures dont la date de fin est future par rapport à aujourd'hui",
            "queryset": StarlinkFactureAbonnement.objects.filter(date_fin__gte=timezone.now().date())
        },
        {
            "question": "Affiche les abonnements de factures avec les informations du client de la facture",
            "queryset": StarlinkFactureAbonnement.objects.select_related('facture', 'facture__client', 'abonnement').all()
        },
        {
            "question": "Récupère les abonnements de factures dont le type d'abonnement lié au kit contient 'Illimité'",
            "queryset": StarlinkFactureAbonnement.objects.select_related('facture', 'abonnement', 'abonnement__type_abonnement').filter(abonnement__type_abonnement__description__icontains='Illimité')
        },
        {
            "question": "Liste les abonnements de factures associés aux factures payées",
            "queryset": StarlinkFactureAbonnement.objects.select_related('facture', 'abonnement').filter(facture__date_paiement__isnull=False)
        },
        {
            "question": "Affiche les 10 abonnements de factures les plus récents triés par date d'insertion",
            "queryset": StarlinkFactureAbonnement.objects.select_related('facture', 'abonnement').order_by('-date_insertion')[:10]
        },
        {
            "question": "Liste les abonnements de factures dont la facture associée possède une remise",
            "queryset": StarlinkFactureAbonnement.objects.select_related('facture', 'abonnement').filter(facture__has_remise=True)
        },
        {
            "question": "Affiche les abonnements de factures avec le statut et le type de facture associés",
            "queryset": StarlinkFactureAbonnement.objects.select_related('facture', 'facture__statut', 'facture__type_facture', 'abonnement').all()
        },
        {
            "question": "Récupère les abonnements de factures dont le client réside dans une province donnée",
            "queryset": StarlinkFactureAbonnement.objects.select_related('facture', 'facture__client', 'facture__client__province', 'abonnement').filter(facture__client__province__province_name='Kirundo')
        },
        {
            "question": "Compte le nombre d'abonnements de factures de période annuelle exacte (12 mois)",
            "sql": "SELECT COUNT(*) AS total FROM starlink_facture_abonnement WHERE periode = 12"
        },
        {
            "question": "Affiche la liste complète des abonnements de factures avec toutes les relations jointes (facture, client, province, abonnement client, type d'abonnement du kit) ordonnée par date de début",
            "queryset": StarlinkFactureAbonnement.objects.select_related('facture', 'facture__client', 'facture__client__province', 'abonnement', 'abonnement__type_abonnement').order_by('date_debut')
        }
    ]