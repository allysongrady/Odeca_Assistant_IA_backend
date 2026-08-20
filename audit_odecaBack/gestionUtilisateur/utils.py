from django.core.exceptions import FieldError, FieldDoesNotExist  # ✅ AJOUTÉ : FieldDoesNotExist pour détecter les faux champs
from rest_framework.exceptions import ValidationError
from rest_framework.pagination import PageNumberPagination


class CustomPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'


class DynamicExpandMixin:

    # ✅ MÉTHODE AJOUTÉE ENTIÈREMENT
    # Rôle : filtrer la liste des "expand" demandés pour ne garder que ceux
    # qui correspondent à de VRAIES relations Django (ForeignKey, OneToOne, ManyToMany...).
    # Sans ça, un champ comme "declaration_images" (qui est juste un SerializerMethodField,
    # calculé "à la main" dans le serializer, PAS une relation du modèle) fait planter
    # select_related() avec un FieldError, car Django ne le trouve pas dans le schéma.
    def _resolve_relation_paths(self, model, orm_paths):
        """
        Parcourt chaque chemin d'expand (ex: 'kit_id__client_id') et vérifie,
        segment par segment, que chaque partie existe bien comme relation
        sur le modèle. Si un segment n'est pas une relation valide (ou n'existe
        pas du tout sur le modèle), on écarte tout le chemin.
        """
        valid_paths = []  # ✅ va contenir uniquement les chemins "sûrs" pour select_related

        for path in orm_paths:
            current_model = model  # on repart du modèle de base à chaque nouveau chemin
            is_valid = True

            # un chemin du type "kit_id__client_id" devient ['kit_id', 'client_id']
            for part in path.split('__'):
                try:
                    # on demande à Django : est-ce que ce champ existe sur ce modèle ?
                    field = current_model._meta.get_field(part)
                except FieldDoesNotExist:
                    # le champ n'existe pas du tout sur le modèle
                    # (cas de "declaration_images" : ce n'est pas un champ du modèle
                    # StarlinkDeclaration, juste un SerializerMethodField côté serializer)
                    is_valid = False
                    break

                # le champ existe, mais est-ce une RELATION (FK, O2O, M2M) ?
                # is_relation = False pour un champ simple comme CharField, IntegerField, etc.
                if not getattr(field, 'is_relation', False):
                    is_valid = False
                    break

                # si c'est bien une relation, on continue en descendant vers le modèle lié
                # pour vérifier le segment suivant (ex: après 'kit_id', on doit chercher
                # 'client_id' dans le modèle StarlinkClientKitAbonnement, pas dans StarlinkDeclaration)
                current_model = field.related_model

            if is_valid:
                valid_paths.append(path)

        return valid_paths

    def get_queryset(self):
        queryset = super().get_queryset()
        expand_param = self.request.query_params.get('expand', '')

        if not expand_param:
            return queryset

        expands = [e.strip() for e in expand_param.split(',') if e.strip()]

        # Validation inchangée : on vérifie toujours que les expands demandés
        # sont bien dans permit_list_expands (ex: declaration_images y est autorisé)
        if hasattr(self, 'permit_list_expands'):
            invalid_expands = [e for e in expands if e not in self.permit_list_expands]
            if invalid_expands:
                valid_expands = ', '.join(self.permit_list_expands)
                raise ValidationError({
                    'expand': f'Paramètres expand invalides : {invalid_expands}. '
                             f'Paramètres autorisés : {valid_expands}'
                })

        orm_paths = [e.replace('.', '__') for e in expands]

        # ✅ LIGNE MODIFIÉE (avant : orm_paths était envoyé directement à select_related)
        # Maintenant on filtre d'abord pour ne garder que les vraies relations.
        # "declaration_images" est donc silencieusement écarté ICI, mais il reste
        # présent dans le paramètre "expand" de la requête HTTP originale — donc
        # le serializer (FlexFieldsModelSerializer / is_expanded) le verra quand même
        # et pourra faire son propre travail d'expansion, indépendamment de select_related.
        relational_paths = self._resolve_relation_paths(queryset.model, orm_paths)

        # ✅ CONDITION MODIFIÉE : on utilise relational_paths au lieu de orm_paths,
        # et on ne fait le select_related que s'il reste au moins un chemin valide
        # (si expand=declaration_images seul est demandé, relational_paths sera vide
        # et on skip carrément le select_related, ce qui évite l'erreur)
        if relational_paths:
            try:
                queryset = queryset.select_related(*relational_paths)
            except FieldError as exc:
                raise ValidationError({'expand': f'Paramètre expand invalide : {str(exc)}. Paths fournis : {relational_paths}'})
        return queryset

    def get_serializer_class(self):
        if hasattr(self, 'serializer_class_read') and hasattr(self, 'serializer_class_write'):
            if self.request.method in ['GET', 'HEAD']:
                return self.serializer_class_read
            return self.serializer_class_write
        return super().get_serializer_class()