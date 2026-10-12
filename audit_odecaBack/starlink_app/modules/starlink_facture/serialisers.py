import re
from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from django.db import transaction
import json
from datetime import datetime

from starlink_app.services.ebms_client import generate_invoice_number

from .models import starlink_facture
from ..starlink_client.serialisers import J_StarlinkClientSerializer
from ..starlink_client.models import StarlinkClient
from ..starlink_facture_type.serialisers import starlink_facture_typeSerializer
from ..starlink_facture_type.models import starlink_facture_type
from ..starlink_facture_statut.serialisers import starlink_facture_statutSerializer
from starlink_app.modules.starlink_client_kit_abonnement.serialisers import StarlinkClientKitAbonnementSerializer
from starlink_app.modules.starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement
from starlink_app.modules.starlink_echeance.serialisers import I_StarlinkEcheanceSerializer

# Import des modèles facture liés
from ..starlink_facture_kit.models import starlink_facture_kit
from ..starlink_facture_kit.serialisers import J_starlink_facture_kitSerializer
from ..starlink_facture_extension.models import starlink_facture_extension
from ..starlink_facture_extension.serialisers import J_starlink_facture_extensionSerializer
from ..starlink_facture_autre_frais.models import starlink_facture_autre_frais
from ..starlink_facture_autre_frais.serialisers import J_starlink_facture_autre_fraisSerializer
from ..starlink_facture_accessoire.models import starlink_facture_accessoire
from ..starlink_facture_accessoire.serialisers import J_starlink_facture_accessoireSerializer
from ..starlink_facture_abonnement.models import starlink_facture_abonnement
from ..starlink_facture_abonnement.serialisers import J_starlink_facture_abonnementSerializer
from ..starlink_facture_echeance.models import starlink_facture_echeance
from ..starlink_facture_echeance.serializers import StarlinkFactureEcheanceSerializer
from ..starlink_proforma_client.serializers import StarlinkProformaClientSerializer


def _generate_client_acronym(nom_client: str) -> str:
    """
    Génère un acronyme à partir du nom du client.
    'Guest House Nganji' -> 'GHN'
    Ignore les mots vides courants (de, la, le, du, et...) et la ponctuation.
    Si un seul mot utile est trouvé, retourne ses 3 premières lettres.
    """
    if not nom_client:
        return "CLI"

    stopwords = {"de", "du", "des", "la", "le", "les", "et", "and", "of", "the"}
    mots = re.findall(r"[A-Za-zÀ-ÖØ-öø-ÿ]+", nom_client)
    mots_utiles = [m for m in mots if m.lower() not in stopwords]

    if not mots_utiles:
        mots_utiles = mots

    if not mots_utiles:
        return "CLI"

    if len(mots_utiles) == 1:
        return mots_utiles[0][:3].upper()

    return "".join(m[0].upper() for m in mots_utiles)


def _generate_num_facture(facture_id: int, nom_client: str, annee: int = None) -> str:
    """Génère un numéro de facture au format FN####-YYYY-MED."""
    return generate_invoice_number(facture_id, nom_client)


class J_starlink_factureSerializer(FlexFieldsModelSerializer):

    client_id = serializers.SerializerMethodField()
    type_facture_id = serializers.SerializerMethodField()
    statut_id = serializers.SerializerMethodField()
    abonnement_id = serializers.SerializerMethodField()
    echeance_id = serializers.SerializerMethodField()
    site_id = serializers.SerializerMethodField()

    def get_client_id(self, obj):
        return obj.client_id_id

    def get_type_facture_id(self, obj):
        return obj.type_facture_id_id

    def get_statut_id(self, obj):
        return obj.statut_id_id

    def get_abonnement_id(self, obj):
        return obj.abonnement_id_id

    def get_echeance_id(self, obj):
        return obj.echeance_id_id

    def get_site_id(self, obj):
        return obj.site_id_id

    def to_representation(self, instance):
        """Ajouter les champs calculés à la représentation"""
        ret = super().to_representation(instance)

        # Ajouter le site (ID uniquement pour éviter une erreur de sérialisation)
        ret['site'] = instance.site_id_id

        # Ajouter les collections imbriquées avec support expand
        ret['kits'] = self.get_kits(instance)
        ret['extensions'] = self.get_extensions(instance)
        ret['accessoires'] = self.get_accessoires(instance)
        ret['autres_frais'] = self.get_autres_frais(instance)
        ret['abonnements'] = self.get_abonnements(instance)

        # Ajouter les cycles multiples (M2M)
        echeances = starlink_facture_echeance.objects.filter(
            facture_id=instance.id
        ).select_related('echeance_id')
        ret['echeances'] = [
            {
                'id': fe.echeance_id_id,
                'description': fe.echeance_id.description if fe.echeance_id else None,
            }
            for fe in echeances
        ]

        return ret

    def get_site(self, obj):
        return obj.site_id

    def get_kits(self, obj):
        """Retourner tous les kits liés à cette facture, avec support expand"""
        kits = starlink_facture_kit.objects.filter(facture_id=obj.id)
        # Passer le contexte expand pour permettre l'expansion imbriquée
        expand_kits = self._get_nested_expand_param('kits')
        return J_starlink_facture_kitSerializer(
            kits,
            many=True,
            expand=expand_kits,
            context=self.context
        ).data

    def get_extensions(self, obj):
        """Retourner toutes les extensions liées à cette facture, avec support expand"""
        extensions = starlink_facture_extension.objects.filter(facture_id=obj.id)
        expand_extensions = self._get_nested_expand_param('extensions')
        return J_starlink_facture_extensionSerializer(
            extensions,
            many=True,
            expand=expand_extensions,
            context=self.context
        ).data

    def get_accessoires(self, obj):
        """Retourner tous les accessoires liés à cette facture, avec support expand"""
        accessoires = starlink_facture_accessoire.objects.filter(facture_id=obj.id)
        expand_accessoires = self._get_nested_expand_param('accessoires')
        return J_starlink_facture_accessoireSerializer(
            accessoires,
            many=True,
            expand=expand_accessoires,
            context=self.context
        ).data

    def get_autres_frais(self, obj):
        """Retourner tous les autres frais liés à cette facture, avec support expand"""
        autres_frais = starlink_facture_autre_frais.objects.filter(facture_id=obj.id)
        expand_autres_frais = self._get_nested_expand_param('autres_frais')
        return J_starlink_facture_autre_fraisSerializer(
            autres_frais,
            many=True,
            expand=expand_autres_frais,
            context=self.context
        ).data

    def get_abonnements(self, obj):
        """Retourner tous les abonnements liés à cette facture, avec support expand"""
        abonnements = starlink_facture_abonnement.objects.filter(facture_id=obj.id)
        expand_abonnements = self._get_nested_expand_param('abonnements')
        return J_starlink_facture_abonnementSerializer(
            abonnements,
            many=True,
            expand=expand_abonnements,
            context=self.context
        ).data

    def _get_nested_expand_param(self, field_name):
        """
        Extrait les paramètres expand pour un champ imbriqué.
        Par exemple, si 'expand=kits.kit' est demandé, retourne ['kit']
        """
        from rest_flex_fields import EXPAND_PARAM

        request = self.context.get('request')
        if not request:
            return []

        expand_param = request.query_params.get(EXPAND_PARAM, '')
        if not expand_param:
            return []

        nested_expands = []
        for item in expand_param.split(','):
            item = item.strip()
            if item.startswith(f"{field_name}."):
                # Extraire la partie après le point
                nested = item.replace(f"{field_name}.", '')
                nested_expands.append(nested)

        return nested_expands

    class Meta:
        model = starlink_facture
        fields = [
            'id', 'num_facture', 'preuve_paiement', 'path_facture',
            'date_insertion', 'date_paiement', 'date_notification', 'date_echeance',
            'client_id', 'type_facture_id', 'statut_id', 'abonnement_id', 'echeance_id',
            'site_id', 'montant', 'montant_payer', 'is_integre_obr', 'invoice_identifier',
            # Champs copiés depuis le client au moment de la création
            # (auparavant absents => invisibles dans le GET malgré leur présence en base)
            'code_client', 'nom_client', 'person_contact', 'adresse', 'nif',
            'telephone_client', 'email_client', 'is_survey', 'is_installation',
            'is_support', 'is_ott', 'is_support_original', 'has_remise', 'remise',
            'proforma_client',
        ]
        expandable_fields = {
            'client_id': J_StarlinkClientSerializer,
            'abonnement_id': StarlinkClientKitAbonnementSerializer,
            'statut_id': starlink_facture_statutSerializer,
            'type_facture_id': starlink_facture_typeSerializer,
            'echeance_id': I_StarlinkEcheanceSerializer,
            'site_id': StarlinkClientKitAbonnementSerializer,
            'proforma_client': StarlinkProformaClientSerializer,
            'kits': (J_starlink_facture_kitSerializer, {'many': True}),
            'extensions': (J_starlink_facture_extensionSerializer, {'many': True}),
            'accessoires': (J_starlink_facture_accessoireSerializer, {'many': True}),
            'autres_frais': (J_starlink_facture_autre_fraisSerializer, {'many': True}),
            'abonnements': (J_starlink_facture_abonnementSerializer, {'many': True}),
        }


class I_starlink_factureSerializer(serializers.ModelSerializer):
    """
    Serializer de mise à jour (PATCH/PUT).
    Les champs FK (site_id, abonnement_id, echeance_id, client_id,
    type_facture_id, statut_id) arrivent comme entiers depuis le frontend.
    On les exclut du Meta.fields pour éviter que DRF génère automatiquement
    des RelatedField qui attendent des instances, et on les traite manuellement.
    """

    # Champs FK déclarés explicitement comme entiers
    client_id       = serializers.IntegerField(required=False)
    type_facture_id = serializers.IntegerField(required=False)
    statut_id       = serializers.IntegerField(required=False)
    abonnement_id   = serializers.IntegerField(required=False, allow_null=True)
    echeance_id     = serializers.IntegerField(required=False, allow_null=True)
    site_id         = serializers.IntegerField(required=False, allow_null=True)
    proforma_client = serializers.IntegerField(required=False, allow_null=True, source='proforma_client_id')

    class Meta:
        model = starlink_facture
        # Lister tous les champs non-FK normaux + nos FK re-déclarés ci-dessus
        fields = [
            'id', 'num_facture',
            'preuve_paiement', 'path_facture',
            'date_insertion', 'date_paiement', 'date_notification', 'date_echeance',
            'montant', 'montant_payer',
            'code_client', 'nom_client', 'person_contact', 'adresse', 'nif',
            'telephone_client', 'email_client',
            'is_survey', 'is_installation', 'is_support', 'is_ott',
            'is_support_original', 'has_remise', 'remise',
            'is_integre_obr', 'invoice_identifier',
            # FK re-déclarés comme IntegerField
            'client_id', 'type_facture_id', 'statut_id',
            'abonnement_id', 'echeance_id', 'site_id', 'proforma_client',
        ]

    def _pop_fk(self, validated_data, field: str):
        """Extrait la valeur FK et retourne son entier (PK)."""
        val = validated_data.pop(field, None)
        if val is None:
            return None
        if isinstance(val, int):
            return val
        return getattr(val, 'pk', None) or getattr(val, 'id', None)

    def create(self, validated_data):
        for fk in ('client_id', 'type_facture_id', 'statut_id',
                   'abonnement_id', 'echeance_id', 'site_id'):
            pk = self._pop_fk(validated_data, fk)
            if pk is not None:
                validated_data[f'{fk}_id'] = pk
        # proforma_client est géré via source='proforma_client_id' → entier direct
        return super().create(validated_data)

    def update(self, instance, validated_data):
        for fk in ('client_id', 'type_facture_id', 'statut_id',
                   'abonnement_id', 'echeance_id', 'site_id'):
            pk = self._pop_fk(validated_data, fk)
            if pk is not None:
                validated_data[f'{fk}_id'] = pk
        return super().update(instance, validated_data)


class StarlinkFactureCreateSerializer(serializers.ModelSerializer):
    """
    Serializer complète pour la création de factures avec insertion dans les tables liées
    Logique similaire à StarlinkProformaClientCreateSerializer
    """
    client_id = serializers.IntegerField(write_only=True)
    type_facture_id = serializers.IntegerField(required=False, write_only=True)
    type_facture = serializers.CharField(required=False, write_only=True)
    statut_id = serializers.IntegerField(required=False, write_only=True)
    abonnement_id = serializers.IntegerField(required=False, allow_null=True, write_only=True)
    echeance_id = serializers.IntegerField(required=False, allow_null=True, write_only=True)
    site_id = serializers.IntegerField(required=False, allow_null=True)
    proforma_client_id = serializers.IntegerField(required=False, allow_null=True, write_only=True)
    is_survey = serializers.BooleanField(required=False, default=False)
    is_installation = serializers.BooleanField(required=False, allow_null=True)
    is_support = serializers.BooleanField(required=False, allow_null=True)
    is_ott = serializers.BooleanField(required=False, allow_null=True)
    montant = serializers.DecimalField(
        max_digits=12,
        decimal_places=2,
        required=False,
        allow_null=True,
    )

    # Données imbriquées
    kits = serializers.JSONField(required=False, write_only=True)
    abonnements = serializers.JSONField(required=False, write_only=True)
    accessoires = serializers.JSONField(required=False, write_only=True)
    autres_frais = serializers.JSONField(required=False, write_only=True)
    extensions = serializers.JSONField(required=False, write_only=True)
    document = serializers.FileField(required=False, write_only=True, allow_null=True)

    class Meta:
        model = starlink_facture
        fields = [
            'id', 'num_facture', 'client_id', 'type_facture_id', 'type_facture', 'statut_id',
            'abonnement_id', 'echeance_id', 'montant', 'montant_payer',
            'site_id',
            'code_client', 'nom_client', 'person_contact', 'adresse', 'nif',
            'telephone_client', 'email_client', 'is_survey', 'is_installation',
            'is_support', 'is_ott', 'is_support_original', 'has_remise', 'remise',
            'date_paiement', 'date_echeance', 'date_notification',
            'kits', 'abonnements', 'accessoires', 'autres_frais', 'extensions',
            'document', 'path_facture', 'preuve_paiement', 'is_integre_obr',
            'proforma_client_id',
        ]
        read_only_fields = ['id', 'num_facture', 'date_insertion']

    def validate_kits(self, value):
        """Valider et normaliser les kits"""
        if not value:
            return []

        if isinstance(value, str):
            value = json.loads(value)

        normalized = []
        for kit in value:
            normalized.append({
                'kit_id': kit.get('KIT_ID') or kit.get('kit_id'),
                'quantite': kit.get('QUANTITE') or kit.get('quantite', 1)
            })
        return normalized

    def validate_abonnements(self, value):
        """Valider et normaliser les abonnements"""
        if not value:
            return []

        if isinstance(value, str):
            value = json.loads(value)

        return [
            {
                'abonnement_id': item.get('abonnement_id') or item.get('ABONNEMENT_ID'),
                'quantite': item.get('quantite') or item.get('QUANTITE', 1),
                'date_debut': item.get('date_debut') or item.get('DATE_DEBUT'),
                'date_fin': item.get('date_fin') or item.get('DATE_FIN'),
                'periode': item.get('periode') or item.get('PERIODE'),
            }
            for item in value
        ]

    def validate_accessoires(self, value):
        """Valider et normaliser les accessoires"""
        if not value:
            return []

        if isinstance(value, str):
            value = json.loads(value)

        normalized = []
        for acc in value:
            normalized.append({
                'accessoire_id': acc.get('ACCESSOIRE_ID') or acc.get('accessoire_id'),
                'quantite': acc.get('QUANTITE') or acc.get('quantite', 1)
            })
        return normalized

    def validate_autres_frais(self, value):
        """Valider et normaliser les autres frais"""
        if not value:
            return []

        if isinstance(value, str):
            value = json.loads(value)

        return [
            {
                'autre_frais_id': item.get('autre_frais_id') or item.get('AUTRE_FRAIS_ID'),
                'montant': item.get('montant', item.get('prix', 0)),
            }
            for item in value
        ]

    def validate_extensions(self, value):
        """Valider et normaliser les extensions"""
        if not value:
            return []

        if isinstance(value, str):
            value = json.loads(value)

        return [
            {
                'materiel_id': item.get('materiel_id') or item.get('MATERIEL_ID'),
                'montant': item.get('montant', item.get('prix', 0)),
                'quantite': item.get('quantite', item.get('QUANTITE', 1)),
                'puissance': item.get('puissance', item.get('PUISSANCE', 0)),
            }
            for item in value
        ]

    def _to_smallint(self, value):
        return 1 if value else 0

    @transaction.atomic
    def create(self, validated_data):
        # Extraire les données imbriquées
        client_id = validated_data.pop('client_id')
        type_facture_id = validated_data.pop('type_facture_id', None)
        type_facture = validated_data.pop('type_facture', None)
        statut_id = validated_data.pop('statut_id', 1)  # Défaut: statut 1
        abonnement_id = validated_data.pop('abonnement_id', None)
        echeance_id = validated_data.pop('echeance_id', None)
        proforma_client_id = validated_data.pop('proforma_client_id', None)

        kits_data = validated_data.pop('kits', [])
        abonnements_data = validated_data.pop('abonnements', [])
        accessoires_data = validated_data.pop('accessoires', [])
        autres_frais_data = validated_data.pop('autres_frais', [])
        extensions_data = validated_data.pop('extensions', [])
        document = validated_data.pop('document', None)

        # --- Extraire TOUS les champs FK avant create() pour éviter
        # "must be a <Model> instance" quand DRF laisse passer des objets ---
        # site_id peut arriver soit comme entier (déclaré IntegerField)
        # soit comme instance (champ FK natif du modèle via I_serializer).
        raw_site_id = validated_data.pop('site_id', None)
        if raw_site_id is not None and not isinstance(raw_site_id, int):
            # C'est une instance FK → extraire la PK
            raw_site_id = getattr(raw_site_id, 'pk', None) or getattr(raw_site_id, 'id', None)

        # Idem pour abonnement_id s'il remonte comme instance
        if abonnement_id is not None and not isinstance(abonnement_id, int):
            abonnement_id = getattr(abonnement_id, 'pk', None) or getattr(abonnement_id, 'id', None)

        # Idem pour echeance_id
        if echeance_id is not None and not isinstance(echeance_id, int):
            echeance_id = getattr(echeance_id, 'pk', None) or getattr(echeance_id, 'id', None)

        if type_facture_id is None and type_facture:
            try:
                type_facture_id = starlink_facture_type.objects.get(
                    description__iexact=type_facture.strip()
                ).pk
            except starlink_facture_type.DoesNotExist:
                raise serializers.ValidationError({
                    'type_facture': 'Type de facture non trouvé'
                })

        if type_facture_id is None:
            raise serializers.ValidationError({
                'type_facture_id': 'Ce champ est obligatoire.'
            })

        # Valider les IDs de clés étrangères
        try:
            client = StarlinkClient.objects.get(id=client_id)
        except StarlinkClient.DoesNotExist:
            raise serializers.ValidationError({"client_id": "Client non trouvé"})

        # Copier les informations du client dans la facture, comme pour une proforma.
        validated_data['code_client'] = validated_data.get('code_client') or client.code or client.code_new or ''
        validated_data['nom_client'] = client.nom or ''
        validated_data['person_contact'] = client.personne_contact or ''
        validated_data['telephone_client'] = client.telephone or ''
        validated_data['email_client'] = client.email or ''
        validated_data['nif'] = client.nif or ''
        validated_data['adresse'] = validated_data.get('adresse') or client.adresse or ''
        validated_data['is_survey'] = self._to_smallint(validated_data.get('is_survey'))
        for field_name in ('is_installation', 'is_support', 'is_ott'):
            if field_name in validated_data and validated_data[field_name] is not None:
                validated_data[field_name] = self._to_smallint(validated_data[field_name])

        import uuid
        validated_data['num_facture'] = f"TEMP-{uuid.uuid4().hex[:12]}"
        validated_data['client_id'] = client
        validated_data['type_facture_id_id'] = type_facture_id
        validated_data['statut_id_id'] = statut_id
        if 'montant' not in validated_data or validated_data['montant'] is None:
            validated_data['montant'] = 0

        # Affecter les FKs via le suffixe _id (entier) — jamais via instance directe
        if abonnement_id:
            validated_data['abonnement_id_id'] = int(abonnement_id)
            validated_data['site_id_id'] = int(raw_site_id) if raw_site_id else int(abonnement_id)
        elif raw_site_id:
            validated_data['site_id_id'] = int(raw_site_id)

        if echeance_id:
            validated_data['echeance_id_id'] = int(echeance_id)

        # Lier la proforma si fournie
        if proforma_client_id:
            from starlink_app.modules.starlink_proforma_client.models import starlink_proforma_client
            try:
                validated_data['proforma_client'] = starlink_proforma_client.objects.get(
                    pk=proforma_client_id
                )
            except starlink_proforma_client.DoesNotExist:
                pass  # Proforma introuvable — on crée quand même la facture sans lien

        # Gérer l'upload du document
        if document:
            try:
                import os
                from django.conf import settings

                upload_dir = os.path.join(settings.MEDIA_ROOT, 'factures')
                os.makedirs(upload_dir, exist_ok=True)

                file_extension = os.path.splitext(document.name)[1]
                file_name = f"facture_{validated_data['num_facture']}{file_extension}"
                file_path = os.path.join(upload_dir, file_name)

                with open(file_path, 'wb+') as destination:
                    for chunk in document.chunks():
                        destination.write(chunk)

                validated_data['path_facture'] = f"media/factures/{file_name}"
            except Exception as e:
                raise serializers.ValidationError({"document": f"Erreur lors de l'upload: {str(e)}"})

        # Créer la facture
        facture = starlink_facture.objects.create(**validated_data)

        # Générer le numéro définitif
        facture.num_facture = _generate_num_facture(facture.id, client.nom)
        facture.save(update_fields=['num_facture'])

        # ===== INSÉRER DANS LES TABLES LIÉES =====

        for kit_data in kits_data:
            starlink_facture_kit.objects.create(
                facture_id=facture,
                kit_id=kit_data.get('kit_id'),
                quantite=kit_data.get('quantite', 1)
            )

        for abonnement_data in abonnements_data:
            starlink_facture_abonnement.objects.create(
                facture_id=facture,
                abonnement_id=abonnement_data.get('abonnement_id'),
                quantite=abonnement_data.get('quantite'),
                date_debut=abonnement_data.get('date_debut'),
                date_fin=abonnement_data.get('date_fin'),
                periode=abonnement_data.get('periode')
            )

        for accessoire_data in accessoires_data:
            starlink_facture_accessoire.objects.create(
                facture_id=facture,
                accessoire_id=accessoire_data.get('accessoire_id'),
                quantite=accessoire_data.get('quantite', 1)
            )

        for autre_frais_data in autres_frais_data:
            starlink_facture_autre_frais.objects.create(
                facture_id=facture,
                autre_frais_id=autre_frais_data.get('autre_frais_id'),
                montant=autre_frais_data.get('montant', 0)
            )

        for extension_data in extensions_data:
            starlink_facture_extension.objects.create(
                facture_id=facture,
                materiel_id=extension_data.get('materiel_id'),
                montant=extension_data.get('montant', 0),
                quantite=extension_data.get('quantite', 1),
                puissance=extension_data.get('puissance', 0)
            )

        return facture