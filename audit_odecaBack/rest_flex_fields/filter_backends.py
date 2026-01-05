from functools import lru_cache
from typing import Optional

from django.core.exceptions import FieldDoesNotExist
from django.db import models
from django.db.models import QuerySet
from rest_framework.compat import coreapi, coreschema
from rest_framework.filters import BaseFilterBackend
from rest_framework.request import Request

# ADAPTATION ADRF : Import conditionnel pour supporter ADRF et DRF standard
try:
    from adrf.viewsets import ViewSetMixin
    ADRF_AVAILABLE = True
except ImportError:
    from rest_framework.viewsets import GenericViewSet
    ADRF_AVAILABLE = False

from rest_flex_fields import (
    FIELDS_PARAM,
    EXPAND_PARAM,
    OMIT_PARAM,
    WILDCARD_VALUES
)

WILDCARD_VALUES_JOINED = ",".join(WILDCARD_VALUES)

from rest_flex_fields.serializers import (
    FlexFieldsModelSerializer,
    FlexFieldsSerializerMixin,
)


class FlexFieldsDocsFilterBackend(BaseFilterBackend):
    """
    Un backend de filtre factice uniquement pour la documentation du schéma.
    A dummy filter backend only for schema/documentation purposes.
    """

    def filter_queryset(self, request, queryset, view):
        return queryset

    @staticmethod
    @lru_cache()
    def _get_field(field_name: str, model: models.Model) -> Optional[models.Field]:
        """
        Récupère un champ de modèle avec cache pour la performance.
        """
        try:
            # noinspection PyProtectedMember
            return model._meta.get_field(field_name)
        except FieldDoesNotExist:
            return None

    @staticmethod
    def _get_expandable_fields(serializer_class: FlexFieldsModelSerializer) -> list:
        """
        Récupère récursivement tous les champs expandables d'un sérialiseur.
        """
        expandable_fields = list(getattr(serializer_class.Meta, 'expandable_fields').items())
        expand_list = []
        while expandable_fields:
            key, cls = expandable_fields.pop()
            cls = cls[0] if hasattr(cls, '__iter__') else cls

            expand_list.append(key)

            # Expansion récursive des champs imbriqués
            if hasattr(cls, "Meta") and issubclass(cls, FlexFieldsSerializerMixin) and hasattr(cls.Meta, "expandable_fields"):
                next_layer = getattr(cls.Meta, 'expandable_fields')
                expandable_fields.extend([(f"{key}.{k}", cls) for k, cls in list(next_layer.items())])

        return expand_list

    @staticmethod
    def _get_fields(serializer_class):
        """
        Récupère les champs définis dans la Meta du sérialiseur.
        """
        fields = getattr(serializer_class.Meta, "fields", [])
        return ",".join(fields)

    def get_schema_fields(self, view):
        """
        Génère les champs de schéma pour la documentation CoreAPI.
        """
        assert (
                coreapi is not None
        ), "coreapi must be installed to use `get_schema_fields()`"
        assert (
                coreschema is not None
        ), "coreschema must be installed to use `get_schema_fields()`"

        serializer_class = view.get_serializer_class()
        if not issubclass(serializer_class, FlexFieldsSerializerMixin):
            return []

        fields = self._get_fields(serializer_class)
        expandable_fields_joined = ",".join(self._get_expandable_fields(serializer_class))

        return [
            coreapi.Field(
                name=FIELDS_PARAM,
                required=False,
                location="query",
                schema=coreschema.String(
                    title="Selected fields",
                    description="Specify required fields by comma",
                ),
                example=(fields or "field1,field2,nested.field") + "," + WILDCARD_VALUES_JOINED,
            ),
            coreapi.Field(
                name=OMIT_PARAM,
                required=False,
                location="query",
                schema=coreschema.String(
                    title="Omitted fields",
                    description="Specify omitted fields by comma",
                ),
                example=(fields or "field1,field2,nested.field") + "," + WILDCARD_VALUES_JOINED,
            ),
            coreapi.Field(
                name=EXPAND_PARAM,
                required=False,
                location="query",
                schema=coreschema.String(
                    title="Expanded fields",
                    description="Specify expanded fields by comma",
                ),
                example=(expandable_fields_joined or "field1,field2,nested.field") + "," + WILDCARD_VALUES_JOINED,
            ),
        ]

    def get_schema_operation_parameters(self, view):
        """
        Génère les paramètres d'opération pour la documentation OpenAPI.
        """
        serializer_class = view.get_serializer_class()
        if not issubclass(serializer_class, FlexFieldsSerializerMixin):
            return []

        fields = self._get_fields(serializer_class)
        expandable_fields = self._get_expandable_fields(serializer_class)
        expandable_fields.extend(WILDCARD_VALUES)

        parameters = [
            {
                "name": FIELDS_PARAM,
                "required": False,
                "in": "query",
                "description": "Specify required fields by comma",
                "schema": {
                    "title": "Selected fields",
                    "type": "string",
                },
                "example": (fields or "field1,field2,nested.field") + "," + WILDCARD_VALUES_JOINED,
            },
            {
                "name": OMIT_PARAM,
                "required": False,
                "in": "query",
                "description": "Specify omitted fields by comma",
                "schema": {
                    "title": "Omitted fields",
                    "type": "string",
                },
                "example": (fields or "field1,field2,nested.field") + "," + WILDCARD_VALUES_JOINED,
            },
            {
                "name": EXPAND_PARAM,
                "required": False,
                "in": "query",
                "description": "Select fields to expand",
                "style": "form",
                "explode": False,
                "schema": {
                    "title": "Expanded fields",
                    "type": "array",
                    "items": {
                        "type": "string",
                        "enum": expandable_fields
                    }
                },
            },
        ]

        return parameters


class FlexFieldsFilterBackend(FlexFieldsDocsFilterBackend):
    """
    Backend de filtre principal qui applique les optimisations de requête
    basées sur les champs flexibles.
    """
    
    def filter_queryset(
        self, request: Request, queryset: QuerySet, view
    ):
        """
        Filtre le queryset en fonction des champs demandés et applique
        les optimisations (only, select_related, prefetch_related).
        
        ADAPTATION ADRF : Le paramètre 'view' est typé de manière générique
        pour supporter à la fois les vues DRF et ADRF.
        """
        if (
            not issubclass(view.get_serializer_class(), FlexFieldsSerializerMixin)
            or request.method != "GET"
        ):
            return queryset

        # Récupération des configurations de la vue
        auto_remove_fields_from_query = getattr(
            view, "auto_remove_fields_from_query", True
        )
        auto_select_related_on_query = getattr(
            view, "auto_select_related_on_query", True
        )
        required_query_fields = list(getattr(view, "required_query_fields", []))

        # Application des champs flexibles au sérialiseur
        serializer = view.get_serializer(  # type: FlexFieldsSerializerMixin
            context=view.get_serializer_context()
        )

        serializer.apply_flex_fields(
            serializer.fields, serializer._flex_options_rep_only
        )
        serializer._flex_fields_rep_applied = True

        # Analyse des champs du modèle pour l'optimisation
        model_fields = []
        nested_model_fields = []
        for field in serializer.fields.values():
            model_field = self._get_field(field.source, queryset.model)
            if model_field:
                model_fields.append(model_field)
                if field.field_name in serializer.expanded_fields or \
                        (model_field.is_relation and not model_field.many_to_one) or \
                        (model_field.is_relation and model_field.many_to_one and not model_field.concrete):  # Inclure GenericForeignKey
                    nested_model_fields.append(model_field)

        # Application de only() pour réduire les champs chargés
        if auto_remove_fields_from_query:
            queryset = queryset.only(
                *(
                    required_query_fields
                    + [
                        model_field.name
                        for model_field in model_fields if (
                            not model_field.is_relation or
                            model_field.many_to_one and model_field.concrete)
                    ]
                )
            )

        # Application des optimisations de relations
        if auto_select_related_on_query and nested_model_fields:
            # select_related pour les relations many-to-one
            queryset = queryset.select_related(
                *(
                    model_field.name
                    for model_field in nested_model_fields if (
                            model_field.is_relation and
                            model_field.many_to_one and
                            model_field.concrete)  # Exclure GenericForeignKey
                )
            )

            # prefetch_related pour les relations many-to-many et one-to-many
            queryset = queryset.prefetch_related(*(
                model_field.name for model_field in nested_model_fields if
                (model_field.is_relation and not model_field.many_to_one) or
                (model_field.is_relation and model_field.many_to_one and not model_field.concrete)  # Inclure GenericForeignKey)
                )
            )

        return queryset

    @staticmethod
    @lru_cache()
    def _get_field(field_name: str, model: models.Model) -> Optional[models.Field]:
        """
        Récupère un champ de modèle avec cache pour la performance.
        Version statique réutilisée depuis la classe parente.
        """
        try:
            # noinspection PyProtectedMember
            return model._meta.get_field(field_name)
        except FieldDoesNotExist:
            return None