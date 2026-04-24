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
    
# @api_view(['GET'])
# def get_historique_consommation_auto_sl(request):
#     sl=request.query_params.get('sl', None)
#      # CORRECTION: URL sans espace
#                 base_url = f"https://apps.mediabox.bi:8030/starlink/usage/?sl={service_line}"
                
#                 response = requests.get(base_url, timeout=30)
                
#                 if response.status_code != 200:
#                     erreurs.append({
#                         'service_line': service_line,
#                         'error': f'HTTP {response.status_code}'
#                     })
#                     continue
                
#                 data = response.json()
                
#                 # Vérifier si la réponse contient des résultats
#                 content = data.get('content', {})
#                 results = content.get('results', [])
                
#                 if not results:
#                     erreurs.append({
#                         'service_line': service_line,
#                         'error': 'Aucune donnée de consommation trouvée'
#                     })
#                     continue
                
#                 # Prendre le premier résultat (service line)
#                 service_data = results[0]
                
#                 # Récupérer le plan de service et la limite
#                 service_plan = service_data.get('servicePlan', {})
                
#                 # Récupérer les cycles de facturation (prendre le plus récent)
#                 billing_cycles = service_data.get('billingCycles', [])
#                 if not billing_cycles:
#                     erreurs.append({
#                         'service_line': service_line,
#                         'error': 'Aucun cycle de facturation trouvé'
#                     })
#                     continue
                
#                 # Prendre le cycle en cours (dernier de la liste)
#                 current_cycle = billing_cycles[-1]
                
#                 # Calculer la consommation totale du cycle actuel
    
#                 data_pool_usage = service_plan.get('dataPoolUsage', {})
#                 data_blocks = data_pool_usage.get('dataBlocks', [])

#                 # Vérifier si la liste n'est pas vide
#                 if data_blocks:
#                     data_block = data_blocks[0]  # premier bloc

#                     totalAmountGB = data_block.get('totalAmountGB', 0)
#                     consumedAmountGB = data_block.get('consumedAmountGB', 0)
#                     startDateUtc = data_block.get('startDateUtc', None)
#                     expirationDateUtc = data_block.get('expirationDateUtc', None)
#                 else:
#                     totalAmountGB = 0
#                     consumedAmountGB = 0
#                     startDateUtc = None
#                     expirationDateUtc = None
               
                
#                 # Consommation totale (priority + standard + opt-in)
#                 # total_consumed_gb = total_priority_gb + total_standard_gb + total_opt_in_gb
#                 total_consumed_gb = consumedAmountGB
               

#                 # Calculer le pourcentage
#                 percentage = (total_consumed_gb / totalAmountGB * 100) if totalAmountGB > 0 else 0
                
#                 current_cycle_data.append({
#                     'service_line': service_line,
#                     'total_consumed_gb': total_consumed_gb,
#                     'totalAmountGB': totalAmountGB,
#                     'percentage': f"{round(percentage, 1)} %",
#                     'startDateUtc': startDateUtc,
#                     'expirationDateUtc': expirationDateUtc
#                 })
#     return Response({