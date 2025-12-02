"""
Cette classe aide à contrôler quels champs peuvent être expandus quand
une collection est demandée via la méthode list.
"""

# ADAPTATION ADRF : Import conditionnel des vues
try:
    from adrf.viewsets import ModelViewSet
    ADRF_AVAILABLE = True
except ImportError:
    from rest_framework.viewsets import ModelViewSet
    ADRF_AVAILABLE = False


class FlexFieldsMixin(object):
    """
    Mixin qui permet de contrôler l'expansion des champs
    dans les vues de liste.
    """
    
    permit_list_expands = []

    def get_serializer_context(self):
        """
        Étend le contexte du sérialiseur avec les expansions permises
        pour les actions de liste.
        """
        default_context = super(FlexFieldsMixin, self).get_serializer_context()

        # Ajout des expansions permises seulement pour l'action list
        if hasattr(self, "action") and self.action == "list":
            default_context["permitted_expands"] = self.permit_list_expands

        return default_context


class FlexFieldsModelViewSet(FlexFieldsMixin, ModelViewSet):
    """
    ViewSet modèle principal avec support des champs flexibles.
    
    ADAPTATION ADRF : Utilise ModelViewSet de ADRF si disponible,
    sinon utilise le ModelViewSet standard de DRF.
    """
    pass