import copy
import importlib
from typing import List, Optional, Tuple

# ADAPTATION ADRF : Import conditionnel des sérialiseurs
try:
    from adrf import serializers
    ADRF_AVAILABLE = True
except ImportError:
    from rest_framework import serializers
    ADRF_AVAILABLE = False

from rest_flex_fields import (
    EXPAND_PARAM,
    FIELDS_PARAM,
    OMIT_PARAM,
    WILDCARD_VALUES,
    MAXIMUM_EXPANSION_DEPTH,
    RECURSIVE_EXPANSION_PERMITTED,
    split_levels,
)


class FlexFieldsSerializerMixin(object):
    """
    Un ModelSerializer qui prend des arguments supplémentaires pour
    "fields", "omit" et "expand" afin de contrôler quels champs sont
    affichés et remplacer les valeurs simples par des sérialisations
    complexes et imbriquées.
    
    ADAPTATION ADRF : Compatible avec les sérialiseurs synchrones et asynchrones.
    """

    expandable_fields = {}
    maximum_expansion_depth: Optional[int] = None
    recursive_expansion_permitted: Optional[bool] = None

    def __init__(self, *args, **kwargs):
        """
        Initialisation du sérialiseur avec gestion des paramètres flexibles.
        """
        expand = list(kwargs.pop(EXPAND_PARAM, []))
        fields = list(kwargs.pop(FIELDS_PARAM, []))
        omit = list(kwargs.pop(OMIT_PARAM, []))
        parent = kwargs.pop("parent", None)

        super(FlexFieldsSerializerMixin, self).__init__(*args, **kwargs)

        self.parent = parent
        self.expanded_fields = []
        self._flex_fields_rep_applied = False

        # Configuration des options flexibles à différents niveaux
        self._flex_options_base = {
            "expand": expand,
            "fields": fields,
            "omit": omit,
        }
        self._flex_options_rep_only = {
            "expand": (
                self._get_permitted_expands_from_query_param(EXPAND_PARAM)
                if not expand
                else []
            ),
            "fields": (self._get_query_param_value(FIELDS_PARAM) if not fields else []),
            "omit": (self._get_query_param_value(OMIT_PARAM) if not omit else []),
        }
        self._flex_options_all = {
            "expand": self._flex_options_base["expand"]
            + self._flex_options_rep_only["expand"],
            "fields": self._flex_options_base["fields"]
            + self._flex_options_rep_only["fields"],
            "omit": self._flex_options_base["omit"]
            + self._flex_options_rep_only["omit"],
        }

    def get_maximum_expansion_depth(self) -> Optional[int]:
        """
        Défini au niveau du sérialiseur ou basé sur le setting MAXIMUM_EXPANSION_DEPTH.
        """
        return self.maximum_expansion_depth or MAXIMUM_EXPANSION_DEPTH

    def get_recursive_expansion_permitted(self) -> bool:
        """
        Défini au niveau du sérialiseur ou basé sur le setting RECURSIVE_EXPANSION_PERMITTED.
        """
        if self.recursive_expansion_permitted is not None:
            return self.recursive_expansion_permitted
        else:
            return RECURSIVE_EXPANSION_PERMITTED

    def to_representation(self, instance):
        """
        Surcharge standard pour appliquer les champs flexibles avant la représentation.
        """
        if not self._flex_fields_rep_applied:
            self.apply_flex_fields(self.fields, self._flex_options_rep_only)
            self._flex_fields_rep_applied = True
        return super().to_representation(instance)

    # ADAPTATION ADRF : Méthode asynchrone optionnelle
    async def to_representation_async(self, instance):
        """
        Version asynchrone de to_representation pour ADRF.
        Permet un traitement asynchrone lors de l'utilisation avec ADRF.
        """
        if not self._flex_fields_rep_applied:
            self.apply_flex_fields(self.fields, self._flex_options_rep_only)
            self._flex_fields_rep_applied = True
        return await super().to_representation(instance)

    def get_fields(self):
        """
        Surcharge pour appliquer les champs flexibles lors de l'obtention des champs.
        """
        fields = super().get_fields()
        self.apply_flex_fields(fields, self._flex_options_base)
        return fields

    def apply_flex_fields(self, fields, flex_options):
        """
        Applique la logique des champs flexibles : expansion, champs sparse et omission.
        """
        expand_fields, next_expand_fields = split_levels(flex_options["expand"])
        sparse_fields, next_sparse_fields = split_levels(flex_options["fields"])
        omit_fields, next_omit_fields = split_levels(flex_options["omit"])

        # Suppression des champs à omettre
        for field_name in self._get_fields_names_to_remove(
            fields, omit_fields, sparse_fields, next_omit_fields
        ):
            fields.pop(field_name)

        # Expansion des champs demandés
        for name in self._get_expanded_field_names(
            expand_fields, omit_fields, sparse_fields, next_omit_fields
        ):
            self.expanded_fields.append(name)

            fields[name] = self._make_expanded_field_serializer(
                name, next_expand_fields, next_sparse_fields, next_omit_fields
            )

        return fields

    def _make_expanded_field_serializer(
        self, name, nested_expand, nested_fields, nested_omit
    ):
        """
        Crée une instance du sérialiseur imbriqué dynamiquement.
        """
        field_options = self._expandable_fields[name]

        if isinstance(field_options, tuple):
            serializer_class = field_options[0]
            settings = copy.deepcopy(field_options[1]) if len(field_options) > 1 else {}
        else:
            serializer_class = field_options
            settings = {}

        # Gestion des chemins lazy pour les sérialiseurs
        if type(serializer_class) == str:
            serializer_class = self._get_serializer_class_from_lazy_string(
                serializer_class
            )

        # Passage du contexte au sérialiseur imbriqué
        if issubclass(serializer_class, serializers.Serializer):
            settings["context"] = self.context

        # Configuration des options flexibles pour les sérialiseurs imbriqués
        if issubclass(serializer_class, FlexFieldsSerializerMixin):
            settings["parent"] = self

            if name in nested_expand:
                settings[EXPAND_PARAM] = nested_expand[name]

            if name in nested_fields:
                settings[FIELDS_PARAM] = nested_fields[name]

            if name in nested_omit:
                settings[OMIT_PARAM] = nested_omit[name]

        return serializer_class(**settings)

    def _get_serializer_class_from_lazy_string(self, full_lazy_path: str):
        """
        Importe dynamiquement une classe de sérialiseur à partir d'un chemin string.
        """
        path_parts = full_lazy_path.split(".")
        class_name = path_parts.pop()
        path = ".".join(path_parts)
        serializer_class, error = self._import_serializer_class(path, class_name)

        # Tentative avec le module serializers par défaut
        if error and not path.endswith(".serializers"):
            serializer_class, error = self._import_serializer_class(
                path + ".serializers", class_name
            )

        if serializer_class:
            return serializer_class

        raise Exception(error)

    def _import_serializer_class(
        self, path: str, class_name: str
    ) -> Tuple[Optional[str], Optional[str]]:
        """
        Importe une classe de sérialiseur et gère les erreurs.
        """
        try:
            module = importlib.import_module(path)
        except ImportError:
            return (
                None,
                "No module found at path: %s when trying to import %s"
                % (path, class_name),
            )

        try:
            return getattr(module, class_name), None
        except AttributeError:
            return None, "No class %s class found in module %s" % (path, class_name)

    def _get_fields_names_to_remove(
        self,
        current_fields: List[str],
        omit_fields: List[str],
        sparse_fields: List[str],
        next_level_omits: List[str],
    ) -> List[str]:
        """
        Supprime les champs trouvés dans la liste d'omission, et si des noms
        sparse sont passés, supprime tous les champs non trouvés dans cette liste.
        """
        sparse = len(sparse_fields) > 0
        to_remove = []

        if not sparse and len(omit_fields) == 0:
            return to_remove

        for field_name in current_fields:
            should_exist = self._should_field_exist(
                field_name, omit_fields, sparse_fields, next_level_omits
            )

            if not should_exist:
                to_remove.append(field_name)

        return to_remove

    def _should_field_exist(
        self,
        field_name: str,
        omit_fields: List[str],
        sparse_fields: List[str],
        next_level_omits: List[str],
    ) -> bool:
        """
        Les omissions de niveau suivant prennent la forme :
        {'champ_ce_niveau': [champ_a_omettre_au_niveau_suivant]}
        Nous ne voulons pas omettre prématurément un champ, par exemple
        "omit=house.rooms.kitchen" ne devrait pas omettre toute la maison
        ou toutes les pièces, seulement la cuisine.
        """
        if field_name in omit_fields and field_name not in next_level_omits:
            return False
        elif self._contains_wildcard_value(sparse_fields):
            return True
        elif len(sparse_fields) > 0 and field_name not in sparse_fields:
            return False
        else:
            return True

    def _get_expanded_field_names(
        self,
        expand_fields: List[str],
        omit_fields: List[str],
        sparse_fields: List[str],
        next_level_omits: List[str],
    ) -> List[str]:
        """
        Récupère la liste des noms de champs à expandre.
        """
        if len(expand_fields) == 0:
            return []

        # Gestion des wildcards pour l'expansion de tous les champs
        if self._contains_wildcard_value(expand_fields):
            expand_fields = self._expandable_fields.keys()

        accum = []

        for name in expand_fields:
            if name not in self._expandable_fields:
                continue

            if not self._should_field_exist(
                name, omit_fields, sparse_fields, next_level_omits
            ):
                continue

            accum.append(name)

        return accum

    @property
    def _expandable_fields(self) -> dict:
        """
        Propriété pour récupérer les champs expandables.
        Plus cohérent avec DRF de déclarer les champs expandables sur la classe Meta,
        mais nous devons supporter les deux emplacements pour des raisons de rétrocompatibilité.
        """
        if hasattr(self, "Meta") and hasattr(self.Meta, "expandable_fields"):
            return self.Meta.expandable_fields

        return self.expandable_fields

    def _get_query_param_value(self, field: str) -> List[str]:
        """
        Permis d'examiner les paramètres de requête seulement si c'est le sérialiseur racine.
        """
        if self.parent:
            return []

        if not hasattr(self, "context") or not self.context.get("request"):
            return []

        # Récupération des valeurs des paramètres de requête
        values = self.context["request"].query_params.getlist(field)

        if not values:
            values = self.context["request"].query_params.getlist(f"{field}[]")

        if values and len(values) == 1:
            values = values[0].split(",")

        # Validation de l'expansion pour chaque chemin
        for expand_path in values:
            self._validate_recursive_expansion(expand_path)
            self._validate_expansion_depth(expand_path)

        return values or []

    def _split_expand_field(self, expand_path: str) -> List[str]:
        """
        Sépare un chemin d'expansion en parties.
        """
        return expand_path.split(".")

    def recursive_expansion_not_permitted(self):
        """
        Exception personnalisable lors de la détection d'une expansion récursive.
        Par défaut, ValidationError.
        """
        raise serializers.ValidationError(detail="Recursive expansion found")

    def _validate_recursive_expansion(self, expand_path: str) -> None:
        """
        Étant donné un expand_path, une chaîne séparée par des points,
        une Exception est levée lorsqu'une expansion récursive est détectée.
        S'applique seulement quand le setting RECURSIVE_EXPANSION est False.
        """
        recursive_expansion_permitted = self.get_recursive_expansion_permitted()
        if recursive_expansion_permitted is True:
            return

        expansion_path = self._split_expand_field(expand_path)
        expansion_length = len(expansion_path)
        expansion_length_unique = len(set(expansion_path))
        if expansion_length != expansion_length_unique:
            self.recursive_expansion_not_permitted()

    def expansion_depth_exceeded(self):
        """
        Exception personnalisable lors du dépassement de la profondeur d'expansion.
        Par défaut, ValidationError.
        """
        raise serializers.ValidationError(detail="Expansion depth exceeded")

    def _validate_expansion_depth(self, expand_path: str) -> None:
        """
        Étant donné un expand_path, une chaîne séparée par des points,
        une Exception est levée lorsque le niveau d'expansion est
        supérieur à la configuration de la propriété `expansion_depth`.
        S'applique seulement quand le setting EXPANSION_DEPTH est défini
        ou que le sérialiseur a sa propre configuration via l'attribut default_expansion_depth.
        """
        maximum_expansion_depth = self.get_maximum_expansion_depth()
        if maximum_expansion_depth is None:
            return

        expansion_path = self._split_expand_field(expand_path)
        if len(expansion_path) > maximum_expansion_depth:
            self.expansion_depth_exceeded()

    def _get_permitted_expands_from_query_param(self, expand_param: str) -> List[str]:
        """
        Si une liste de permitted_expands a été passée dans le contexte,
        s'assure que les champs "expand" des paramètres de requête
        sont conformes.
        """
        expand = self._get_query_param_value(expand_param)

        if "permitted_expands" in self.context:
            permitted_expands = self.context["permitted_expands"]

            if self._contains_wildcard_value(expand):
                return permitted_expands
            else:
                return list(set(expand) & set(permitted_expands))

        return expand

    def _contains_wildcard_value(self, expand_values: List[str]) -> bool:
        """
        Vérifie si les valeurs d'expansion contiennent des wildcards.
        """
        if WILDCARD_VALUES is None:
            return False
        intersecting_values = list(set(expand_values) & set(WILDCARD_VALUES))
        return len(intersecting_values) > 0


class FlexFieldsModelSerializer(FlexFieldsSerializerMixin, serializers.ModelSerializer):
    """
    Sérialiseur modèle principal avec support des champs flexibles.
    ADAPTATION ADRF : Utilise serializers.ModelSerializer de ADRF si disponible.
    """
    pass