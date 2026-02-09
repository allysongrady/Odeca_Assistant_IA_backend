from rest_framework import serializers
from .models import starlink_proforma_client
from starlink_app.modules.starlink_proforma_kit.models import starlink_proforma_kit
from starlink_app.modules.starlink_proforma_abonnement.models import starlink_proforma_abonnement
from starlink_app.modules.starlink_proforma_accessoire.models import starlink_proforma_accessoire
from starlink_app.modules.starlink_client.models import StarlinkClient
from django.db import transaction


class ProformaKitSerializer(serializers.Serializer):
    KIT_ID = serializers.IntegerField(source='kit_id')
    QUANTITE = serializers.IntegerField(source='quantite')


class ProformaAbonnementSerializer(serializers.Serializer):
    abonnement_id = serializers.IntegerField()
    quantite = serializers.IntegerField()
    date_debut = serializers.DateTimeField(required=False, allow_null=True)
    date_fin = serializers.DateTimeField(required=False, allow_null=True)
    periode = serializers.IntegerField(required=False, allow_null=True)


class ProformaAccessoireSerializer(serializers.Serializer):
    ACCESSOIRE_ID = serializers.IntegerField(source='accessoire_id')
    QUANTITE = serializers.IntegerField(source='quantite')


class StarlinkProformaClientCreateSerializer(serializers.ModelSerializer):
    client_id = serializers.IntegerField(write_only=True)
    code_client = serializers.CharField(write_only=True)
    proforma_type = serializers.CharField()
    is_survey = serializers.BooleanField()
    kits = ProformaKitSerializer(many=True, required=False, write_only=True)
    abonnements = ProformaAbonnementSerializer(many=True, required=False, write_only=True)
    accessoires = ProformaAccessoireSerializer(many=True, required=False, write_only=True)

    class Meta:
        model = starlink_proforma_client
        fields = [
            'id_proforma_client', 'client_id', 'code_client', 'proforma_type', 
            'is_survey', 'kits', 'abonnements', 'accessoires',
            'nom_client', 'person_contact', 'adresse', 'nif', 
            'telephone_client', 'email_client', 'reference_proforma',
            'path_profomat', 'date_insertion'
        ]
        read_only_fields = ['id_proforma_client', 'date_insertion', 'reference_proforma']

    @transaction.atomic
    def create(self, validated_data):
        # Extraire les données imbriquées
        client_id = validated_data.pop('client_id')
        code_client = validated_data.pop('code_client')
        kits_data = validated_data.pop('kits', [])
        abonnements_data = validated_data.pop('abonnements', [])
        accessoires_data = validated_data.pop('accessoires', [])

        # Récupérer les informations du client
        try:
            client = StarlinkClient.objects.get(id=client_id)
            validated_data['nom_client'] = client.nom or ''
            validated_data['person_contact'] = client.personne_contact or ''
            validated_data['telephone_client'] = client.telephone or ''
            validated_data['email_client'] = client.email or ''
            validated_data['nif'] = client.nif or ''
            validated_data['code_user'] = code_client
        except StarlinkClient.DoesNotExist:
            raise serializers.ValidationError({"client_id": "Client non trouvé"})

        # Convertir is_survey en SmallIntegerField
        validated_data['is_survey'] = 1 if validated_data.get('is_survey') else 0

        # Générer la référence proforma (max 30 caractères)
        import datetime
        # Format court: PRO-YYYYMMDD-HHMMSS (20 caractères max)
        timestamp = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
        validated_data['reference_proforma'] = f"REF-MBX-{timestamp}"

        # Créer le proforma client
        proforma_client = starlink_proforma_client.objects.create(**validated_data)

        # Créer les kits associés
        for kit_data in kits_data:
            starlink_proforma_kit.objects.create(
                id_proformat_client=proforma_client,
                kit_id=kit_data.get('kit_id'),
                quantite=kit_data.get('quantite', 1)
            )

        # Créer les abonnements associés
        for abonnement_data in abonnements_data:
            starlink_proforma_abonnement.objects.create(
                id_proformat_client=proforma_client,
                abonnement_id=abonnement_data.get('abonnement_id'),
                quantite=abonnement_data.get('quantite'),
                date_debut=abonnement_data.get('date_debut'),
                date_fin=abonnement_data.get('date_fin'),
                periode=abonnement_data.get('periode')
            )

        # Créer les accessoires associés
        for accessoire_data in accessoires_data:
            starlink_proforma_accessoire.objects.create(
                id_proformat_client=proforma_client,
                accessoire_id=accessoire_data.get('accessoire_id'),
                quantite=accessoire_data.get('quantite', 1)
            )

        return proforma_client


class StarlinkProformaClientSerializer(serializers.ModelSerializer):
    kits = serializers.SerializerMethodField()
    abonnements = serializers.SerializerMethodField()
    accessoires = serializers.SerializerMethodField()

    class Meta:
        model = starlink_proforma_client
        fields = '__all__'

    def get_kits(self, obj):
        kits = starlink_proforma_kit.objects.filter(id_proformat_client=obj)
        return [{'kit_id': k.kit_id, 'quantite': k.quantite} for k in kits]

    def get_abonnements(self, obj):
        abonnements = starlink_proforma_abonnement.objects.filter(id_proformat_client=obj)
        return [{
            'abonnement_id': a.abonnement_id,
            'quantite': a.quantite,
            'date_debut': a.date_debut,
            'date_fin': a.date_fin,
            'periode': a.periode
        } for a in abonnements]

    def get_accessoires(self, obj):
        accessoires = starlink_proforma_accessoire.objects.filter(id_proformat_client=obj)
        return [{'accessoire_id': a.accessoire_id, 'quantite': a.quantite} for a in accessoires]
