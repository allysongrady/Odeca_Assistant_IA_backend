from .serialisers import *
from .models import historique_consommation
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filters import historique_consommationFilter
from gestionUtilisateur.utils import DynamicExpandMixin
from rest_framework import viewsets
from rest_framework.pagination import PageNumberPagination

class CustomPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'

class historique_consommationAPIView(viewsets.ReadOnlyModelViewSet):
    queryset = historique_consommation.objects.all().order_by('-id')
    serializer_class = J_historique_consommationSerializer
    # serializer_class_write = I_historique_consommationSerializer
    filterset_class = historique_consommationFilter
    pagination_class = CustomPagination
    search_fields = [
    'date_insertion',
    'date_debut',
    'date_fin',
    'sl',
    'acc',
            ]   
    def paginate_queryset(self, queryset):
        """
        Permet de désactiver la pagination avec ?no_pagination=true
        """
        if self.request.query_params.get("no_pagination", "false").lower() == "true":
            return None
        return super().paginate_queryset(queryset)
    
    
    
    
from rest_framework.decorators import api_view
from rest_framework.response import Response
import requests
from datetime import datetime


def format_date(date_str):
    try:
        # gérer le Z (UTC)
        return datetime.fromisoformat(date_str.replace("Z", "+00:00")).strftime("%Y-%m-%d")
    except Exception:
        return None


# @api_view(['GET'])
# def get_historique_consommation_auto_sl(request):

#     base_url = "https://apps.mediabox.bi:8030/starlink/usage/"
#     erreurs = []
#     saved_data = []

#     try:
#         response = requests.get(base_url, timeout=30)
#         response.raise_for_status()

#         api_data = response.json()
#         content = api_data.get('content', {})
#         results = content.get('results', [])

#         for result in results:

#             billing_cycles = result.get('billingCycles', [])
#             contenu = billing_cycles[0] if billing_cycles else {}

#             startDate = format_date(contenu.get('startDate'))
#             endDate = format_date(contenu.get('endDate'))

#             payload = {
#                 'acc': result.get('accountNumber'),
#                 'sl': result.get('serviceLineNumber'),
#                 'date_debut': startDate,
#                 'date_fin': endDate,
#                 'content': contenu
#             }

#             serializer = I_historique_consommationSerializer(data=payload)

#             if serializer.is_valid():
#                 serializer.save()
#                 saved_data.append(serializer.data)
#             else:
#                 erreurs.append({
#                     'sl': payload['sl'],
#                     'errors': serializer.errors
#                 })

#         return Response({
#             'message': "Traitement terminé",
#             'saved_count': len(saved_data),
#             'error_count': len(erreurs),
#             'errors': erreurs  # utile pour debug
#         })

#     except requests.exceptions.RequestException as e:
#         return Response({'error': f'Erreur API: {str(e)}'}, status=500)

#     except Exception as e:
#         return Response({'error': str(e)}, status=500)
    
@api_view(['GET'])
def get_historique_consommation_auto_sl(request):

    base_url = "https://apps.mediabox.bi:8030/starlink/usage/"

    erreurs = []

    saved_count = 0
    skipped_count = 0
    processed_count = 0

    page = 0
    limit = 100

    # base existante en BD (anti-doublon rapide)
    existing_records = set(
        historique_consommation.objects.values_list(
            'sl',
            'date_debut',
            'date_fin'
        )
    )

    total_in_db_before = historique_consommation.objects.count()

    try:

        while True:

            response = requests.get(
                base_url,
                params={
                    "page": page,
                    "limit": limit
                },
                timeout=30
            )

            response.raise_for_status()

            api_data = response.json()
            content = api_data.get('content', {})
            results = content.get('results', [])

            if not results:
                break

            for result in results:

                billing_cycles = result.get('billingCycles', [])

                if not billing_cycles:
                    continue

                contenu = billing_cycles[0]

                payload = {
                    'acc': result.get('accountNumber'),
                    'sl': result.get('serviceLineNumber'),
                    'date_debut': format_date(contenu.get('startDate')),
                    'date_fin': format_date(contenu.get('endDate')),
                    'content': contenu
                }

                key = (
                    payload['sl'],
                    payload['date_debut'],
                    payload['date_fin']
                )

                processed_count += 1

                # 🔴 DUPLICAT CHECK
                if key in existing_records:
                    skipped_count += 1
                    continue

                serializer = I_historique_consommationSerializer(data=payload)

                if serializer.is_valid():
                    serializer.save()
                    saved_count += 1
                    existing_records.add(key)
                else:
                    erreurs.append({
                        'sl': payload['sl'],
                        'errors': serializer.errors
                    })

            page += 1

        return Response({
            'message': 'Traitement terminé',

            # 📊 stats API
            'api_pages_processed': page,
            'api_records_processed': processed_count,

            # 💾 stats BD
            'db_total_before_import': total_in_db_before,
            'db_total_after_import': historique_consommation.objects.count(),

            # 📌 actions
            'saved_count': saved_count,
            'skipped_duplicates_count': skipped_count,
            'error_count': len(erreurs),

            # 🧾 debug
            'errors': erreurs
        })

    except requests.exceptions.RequestException as e:
        return Response({
            'error': f'Erreur API: {str(e)}'
        }, status=500)

    except Exception as e:
        return Response({
            'error': str(e)
        }, status=500)  