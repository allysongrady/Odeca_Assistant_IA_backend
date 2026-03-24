from rest_framework import serializers

from starlink_app.modules.starlink_extension_materiels.models import StarlinkExtensionMateriels
from starlink_app.modules.starlink_autre_frais.serialisers import I_StarlinkAutreFraisSerializer
from starlink_app.modules.starlink_autre_frais.models import StarlinkAutreFrais
from starlink_app.modules.starlink_proforma_extension.models import StarlinkProformaExtension
from starlink_app.modules.starlink_proforma_autre_frais.models import StarlinkProformaAutreFrais
from .models import starlink_proforma_client
from starlink_app.modules.starlink_proforma_kit.models import starlink_proforma_kit
from starlink_app.modules.starlink_proforma_abonnement.models import starlink_proforma_abonnement
from starlink_app.modules.starlink_proforma_accessoire.models import starlink_proforma_accessoire
from starlink_app.modules.starlink_client.models import StarlinkClient
from starlink_app.modules.starlink_type_kit.models import StarlinkTypeKit
from starlink_app.modules.starlink_type_abonnement.models import StarlinkTypeAbonnement
from django.db import transaction


# Serializers pour les expands
class StarlinkTypeKitExpandSerializer(serializers.ModelSerializer):
    class Meta:
        model = StarlinkTypeKit
        fields = ['id', 'nom', 'description', 'image', 'htva', 'tva', 'ttc', 'prix']


class StarlinkTypeAbonnementExpandSerializer(serializers.ModelSerializer):
    class Meta:
        model = StarlinkTypeAbonnement
        fields = ['id', 'description', 'prix_htva', 'tva', 'prix_ttc', 'prix_bif']


class ProformaKitExpandSerializer(serializers.Serializer):
    kit_id = serializers.IntegerField()
    quantite = serializers.IntegerField()
    kit_details = serializers.SerializerMethodField()

    def get_kit_details(self, obj):
        try:
            kit = StarlinkTypeKit.objects.get(id=obj['kit_id'])
            return StarlinkTypeKitExpandSerializer(kit).data
        except StarlinkTypeKit.DoesNotExist:
            return None


class ProformaAbonnementExpandSerializer(serializers.Serializer):
    abonnement_id = serializers.IntegerField()
    quantite = serializers.IntegerField()
    date_debut = serializers.DateTimeField(allow_null=True, required=False)
    date_fin = serializers.DateTimeField(allow_null=True, required=False)
    periode = serializers.IntegerField(allow_null=True, required=False)
    abonnement_details = serializers.SerializerMethodField()

    def get_abonnement_details(self, obj):
        try:
            abonnement = StarlinkTypeAbonnement.objects.get(id=obj['abonnement_id'])
            return StarlinkTypeAbonnementExpandSerializer(abonnement).data
        except StarlinkTypeAbonnement.DoesNotExist:
            return None

class ProformaAutreFraisExpandSerializer(serializers.Serializer):
    autre_frais_id = serializers.IntegerField()
    montant = serializers.CharField(allow_null=True, required=False)
    autre_frais_details = serializers.SerializerMethodField()

    def get_autre_frais_details(self, obj):
        try:
            autre_frais = StarlinkAutreFrais.objects.get(autre_frais_id=obj["autre_frais_id"])
            return I_StarlinkAutreFraisSerializer(autre_frais).data
        except StarlinkAutreFrais.DoesNotExist:
            return None

class ExtensionMaterielsExpandSerializer(serializers.ModelSerializer):
    class Meta:
        model = StarlinkExtensionMateriels
        fields = ["materiel_id", "description"]


class ProformaExtensionExpandSerializer(serializers.Serializer):
    materiel_id = serializers.IntegerField()
    montant = serializers.CharField(allow_null=True, required=False)
    quantite = serializers.IntegerField(allow_null=True, required=False)
    materiel_details = serializers.SerializerMethodField()

    def get_materiel_details(self, obj):
        try:
            materiel = StarlinkExtensionMateriels.objects.get(materiel_id=obj["materiel_id"])
            return ExtensionMaterielsExpandSerializer(materiel).data
        except StarlinkExtensionMateriels.DoesNotExist:
            return None

class StarlinkProformaClientCreateSerializer(serializers.ModelSerializer):
    client_id = serializers.IntegerField(write_only=True)
    code_client = serializers.CharField(write_only=True)
    proforma_type = serializers.CharField()
    is_survey = serializers.BooleanField()
    is_installation = serializers.BooleanField(required=False)
    is_support = serializers.BooleanField(required=False)
    is_ott = serializers.BooleanField(required=False)
    est_notifier = serializers.IntegerField(required=False, default=0)
    kits = serializers.JSONField(required=False, write_only=True)
    abonnements = serializers.JSONField(required=False, write_only=True)
    accessoires = serializers.JSONField(required=False, write_only=True)
    autres_frais = serializers.JSONField(required=False, write_only=True)
    extensions = serializers.JSONField(required=False, write_only=True)
    document = serializers.FileField(required=False, write_only=True, allow_null=True)

    class Meta:
        model = starlink_proforma_client
        fields = [
            'id_proforma_client', 'client_id', 'code_client', 'proforma_type', 
            'is_survey', 'is_installation', 'is_support', 'is_ott', 'est_notifier',
            'kits', 'abonnements', 'accessoires', 'document',
            'nom_client', 'person_contact', 'adresse', 'nif', 
            'telephone_client', 'email_client', 'reference_proforma',
            'path_profomat', 'date_insertion','autres_frais', 'extensions','remise','is_support_original','has_remise'
        ]
        read_only_fields = ['id_proforma_client', 'date_insertion', 'reference_proforma', 'path_profomat']

    def validate_kits(self, value):
        """Valider et normaliser les kits"""
        if not value:
            return []
        
        # Si c'est une string JSON, la parser
        if isinstance(value, str):
            import json
            value = json.loads(value)
        
        # Normaliser les clés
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
        
        # Si c'est une string JSON, la parser
        if isinstance(value, str):
            import json
            value = json.loads(value)
        
        return value

    def validate_accessoires(self, value):
        """Valider et normaliser les accessoires"""
        if not value:
            return []
        
        # Si c'est une string JSON, la parser
        if isinstance(value, str):
            import json
            value = json.loads(value)
        
        # Normaliser les clés
        normalized = []
        for acc in value:
            normalized.append({
                'accessoire_id': acc.get('ACCESSOIRE_ID') or acc.get('accessoire_id'),
                'quantite': acc.get('QUANTITE') or acc.get('quantite', 1)
            })
        return normalized

    @transaction.atomic
    def create(self, validated_data):
        # Extraire les données imbriquées
        client_id = validated_data.pop('client_id')
        code_client = validated_data.pop('code_client')
        kits_data = validated_data.pop('kits', [])
        abonnements_data = validated_data.pop('abonnements', [])
        accessoires_data = validated_data.pop('accessoires', [])
        document = validated_data.pop('document', None)

        autres_frais_data = validated_data.pop('autres_frais', [])
        extensions_data = validated_data.pop('extensions', [])
        remise_data = validated_data.pop('remise',None)
        is_support_original_data = validated_data.pop('is_support_original',None)
        has_remise_data = validated_data.pop('has_remise',None)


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
        
        # Convertir is_installation, is_support, is_ott en SmallIntegerField
        if 'is_installation' in validated_data:
            validated_data['is_installation'] = 1 if validated_data.pop('is_installation') else 0
        if 'is_support' in validated_data:
            validated_data['is_support'] = 1 if validated_data.pop('is_support') else 0
        if 'is_ott' in validated_data:
            validated_data['is_ott'] = 1 if validated_data.pop('is_ott') else 0
        
        # Convertir is_installation en SmallIntegerField si présent
        if 'is_installation' in validated_data:
            validated_data['is_installation'] = 1 if validated_data.get('is_installation') else 0
        
        # Convertir is_support en SmallIntegerField si présent
        if 'is_support' in validated_data:
            validated_data['is_support'] = 1 if validated_data.get('is_support') else 0

        # Générer la référence proforma (max 30 caractères)
        import datetime
        import os
        from django.conf import settings
        
        # Format court: PRO-YYYYMMDD-HHMMSS (20 caractères max)
        timestamp = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
        validated_data['reference_proforma'] = f"PRO-{timestamp}"

        # Gérer l'upload du document
        if document:
            try:
                # Créer le dossier si nécessaire
                upload_dir = os.path.join(settings.MEDIA_ROOT, 'proformas')
                os.makedirs(upload_dir, exist_ok=True)
                
                # Générer un nom de fichier unique
                file_extension = os.path.splitext(document.name)[1]
                file_name = f"proforma_{validated_data['reference_proforma']}{file_extension}"
                file_path = os.path.join(upload_dir, file_name)
                
                # Sauvegarder le fichier
                with open(file_path, 'wb+') as destination:
                    for chunk in document.chunks():
                        destination.write(chunk)
                
                # Stocker le chemin relatif avec media/
                validated_data['path_profomat'] = f"media/proformas/{file_name}"
            except Exception as e:
                raise serializers.ValidationError({"document": f"Erreur lors de l'upload: {str(e)}"})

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
        # Créer les autres frais associés
        for autre_frais_data in autres_frais_data:
            try:
                autre_frais = StarlinkAutreFrais.objects.get(autre_frais_id=autre_frais_data.get('autre_frais_id'))
                StarlinkProformaAutreFrais.objects.create(
                    id_proformat_client=proforma_client,
                    autre_frais_id=autre_frais,
                    montant=autre_frais_data.get('prix', 0)
                )
            except StarlinkAutreFrais.DoesNotExist:
                raise serializers.ValidationError({"autre_frais_id": f"Autre frais {autre_frais_data.get('autre_frais_id')} non trouvé"})

        # Créer les extensions associées
        for extension_data in extensions_data:
            try:
                materiel = StarlinkExtensionMateriels.objects.get(materiel_id=extension_data.get('materiel_id'))
                StarlinkProformaExtension.objects.create(
                    id_proformat_client=proforma_client,
                    materiel_id=materiel,
                    montant=extension_data.get('prix', 0),
                    quantite=extension_data.get('quantite', 1)
                )
            except StarlinkExtensionMateriels.DoesNotExist:
                raise serializers.ValidationError({"materiel_id": f"Matériel {extension_data.get('materiel_id')} non trouvé"})

        return proforma_client

    @transaction.atomic
    def update(self, instance, validated_data):
        # Extraire les données imbriquées
        kits_data = validated_data.pop('kits', None)
        abonnements_data = validated_data.pop('abonnements', None)
        accessoires_data = validated_data.pop('accessoires', None)
        autres_frais_data = validated_data.pop('autres_frais', None)
        extensions_data = validated_data.pop('extensions', None)
        document = validated_data.pop('document', None)
        
        # Extraire client_id et code_client s'ils sont présents
        client_id = validated_data.pop('client_id', None)
        code_client = validated_data.pop('code_client', None)
        
        # Mettre à jour les informations du client si client_id est fourni
        if client_id:
            try:
                client = StarlinkClient.objects.get(id=client_id)
                validated_data['nom_client'] = client.nom or ''
                validated_data['person_contact'] = client.personne_contact or ''
                validated_data['telephone_client'] = client.telephone or ''
                validated_data['email_client'] = client.email or ''
                validated_data['nif'] = client.nif or ''
                if code_client:
                    validated_data['code_user'] = code_client
            except StarlinkClient.DoesNotExist:
                raise serializers.ValidationError({"client_id": "Client non trouvé"})
        
        # Convertir les booléens en SmallIntegerField
        if 'is_survey' in validated_data:
            validated_data['is_survey'] = 1 if validated_data.get('is_survey') else 0
        if 'is_installation' in validated_data:
            validated_data['is_installation'] = 1 if validated_data.get('is_installation') else 0
        if 'is_support' in validated_data:
            validated_data['is_support'] = 1 if validated_data.get('is_support') else 0
        
        # Gérer l'upload du document
        if document:
            try:
                import os
                from django.conf import settings
                
                # Créer le dossier si nécessaire
                upload_dir = os.path.join(settings.MEDIA_ROOT, 'proformas')
                os.makedirs(upload_dir, exist_ok=True)
                
                # Générer un nom de fichier unique
                file_extension = os.path.splitext(document.name)[1]
                file_name = f"proforma_{instance.reference_proforma}{file_extension}"
                file_path = os.path.join(upload_dir, file_name)
                
                # Sauvegarder le fichier
                with open(file_path, 'wb+') as destination:
                    for chunk in document.chunks():
                        destination.write(chunk)
                
                # Stocker le chemin relatif avec media/
                validated_data['path_profomat'] = f"media/proformas/{file_name}"
            except Exception as e:
                raise serializers.ValidationError({"document": f"Erreur lors de l'upload: {str(e)}"})
        
        # Mettre à jour les champs du proforma client
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        
        # Mettre à jour les kits si fournis
        if kits_data is not None:
            # Supprimer les anciens kits
            starlink_proforma_kit.objects.filter(id_proformat_client=instance).delete()
            # Créer les nouveaux kits
            for kit_data in kits_data:
                starlink_proforma_kit.objects.create(
                    id_proformat_client=instance,
                    kit_id=kit_data.get('kit_id'),
                    quantite=kit_data.get('quantite', 1)
                )
        
        # Mettre à jour les abonnements si fournis
        if abonnements_data is not None:
            # Supprimer les anciens abonnements
            starlink_proforma_abonnement.objects.filter(id_proformat_client=instance).delete()
            # Créer les nouveaux abonnements
            for abonnement_data in abonnements_data:
                starlink_proforma_abonnement.objects.create(
                    id_proformat_client=instance,
                    abonnement_id=abonnement_data.get('abonnement_id'),
                    quantite=abonnement_data.get('quantite'),
                    date_debut=abonnement_data.get('date_debut'),
                    date_fin=abonnement_data.get('date_fin'),
                    periode=abonnement_data.get('periode')
                )
        
        # Mettre à jour les accessoires si fournis
        if accessoires_data is not None:
            # Supprimer les anciens accessoires
            starlink_proforma_accessoire.objects.filter(id_proformat_client=instance).delete()
            # Créer les nouveaux accessoires
            for accessoire_data in accessoires_data:
                starlink_proforma_accessoire.objects.create(
                    id_proformat_client=instance,
                    accessoire_id=accessoire_data.get('accessoire_id'),
                    quantite=accessoire_data.get('quantite', 1)
                )
        
        # Mettre à jour les autres frais si fournis
        if autres_frais_data is not None:
            # Supprimer les anciens autres frais
            StarlinkProformaAutreFrais.objects.filter(id_proformat_client=instance).delete()
            # Créer les nouveaux autres frais
            for autre_frais_data in autres_frais_data:
                try:
                    autre_frais = StarlinkAutreFrais.objects.get(autre_frais_id=autre_frais_data.get('autre_frais_id'))
                    StarlinkProformaAutreFrais.objects.create(
                        id_proformat_client=instance,
                        autre_frais_id=autre_frais,
                        montant=autre_frais_data.get('prix', 0)
                    )
                except StarlinkAutreFrais.DoesNotExist:
                    raise serializers.ValidationError({"autre_frais_id": f"Autre frais {autre_frais_data.get('autre_frais_id')} non trouvé"})
        
        # Mettre à jour les extensions si fournis
        if extensions_data is not None:
            # Supprimer les anciennes extensions
            StarlinkProformaExtension.objects.filter(id_proformat_client=instance).delete()
            # Créer les nouvelles extensions
            for extension_data in extensions_data:
                try:
                    materiel = StarlinkExtensionMateriels.objects.get(materiel_id=extension_data.get('materiel_id'))
                    StarlinkProformaExtension.objects.create(
                        id_proformat_client=instance,
                        materiel_id=materiel,
                        montant=extension_data.get('prix', 0),
                        quantite=extension_data.get('quantite', 1)
                    )
                except StarlinkExtensionMateriels.DoesNotExist:
                    raise serializers.ValidationError({"materiel_id": f"Matériel {extension_data.get('materiel_id')} non trouvé"})
        
        return instance


class StarlinkProformaClientSerializer(serializers.ModelSerializer):
    kits = serializers.SerializerMethodField()
    abonnements = serializers.SerializerMethodField()
    accessoires = serializers.SerializerMethodField()
    extension_materiels = serializers.SerializerMethodField()
    autre_frais = serializers.SerializerMethodField()


    class Meta:
        model = starlink_proforma_client
        fields = '__all__'

    def get_kits(self, obj):
        kits = starlink_proforma_kit.objects.filter(id_proformat_client=obj)
        kits_data = [{'kit_id': k.kit_id, 'quantite': k.quantite} for k in kits]
        
        # Check if expand is requested
        request = self.context.get('request')
        if request and 'expand' in request.query_params:
            expand_param = request.query_params.get('expand', '')
            expand_fields = [field.strip() for field in expand_param.split(',')]
            
            # Support multiple syntaxes: kits, kits.kit_id, kit_details
            should_expand = any(
                field in ['kits', 'kit_details'] or field.startswith('kits.')
                for field in expand_fields
            )
            
            if should_expand:
                return ProformaKitExpandSerializer(kits_data, many=True).data
        
        return kits_data

    def get_abonnements(self, obj):
        abonnements = starlink_proforma_abonnement.objects.filter(id_proformat_client=obj)
        abonnements_data = [{
            'abonnement_id': a.abonnement_id,
            'quantite': a.quantite,
            'date_debut': a.date_debut,
            'date_fin': a.date_fin,
            'periode': a.periode
        } for a in abonnements]
        
        # Check if expand is requested
        request = self.context.get('request')
        if request and 'expand' in request.query_params:
            expand_param = request.query_params.get('expand', '')
            expand_fields = [field.strip() for field in expand_param.split(',')]
            
            # Support multiple syntaxes: abonnements, abonnements.abonnement_id, abonnement_details
            should_expand = any(
                field in ['abonnements', 'abonnement_details'] or field.startswith('abonnements.')
                for field in expand_fields
            )
            
            if should_expand:
                return ProformaAbonnementExpandSerializer(abonnements_data, many=True).data
        
        return abonnements_data

    def get_accessoires(self, obj):
        accessoires = starlink_proforma_accessoire.objects.filter(id_proformat_client=obj)
        return [{'accessoire_id': a.accessoire_id, 'quantite': a.quantite} for a in accessoires]

    def get_autre_frais(self, obj):
        autre_frais = StarlinkProformaAutreFrais.objects.filter(id_proformat_client=obj)
        autre_frais_data = [{'autre_frais_id': a.autre_frais_id.autre_frais_id if a.autre_frais_id else None, 'montant': a.montant} for a in autre_frais]
        
        # Check if expand is requested
        request = self.context.get('request')
        if request and 'expand' in request.query_params:
            expand_param = request.query_params.get('expand', '')
            expand_fields = [field.strip() for field in expand_param.split(',')]
            
            should_expand = any(
                field in ['autre_frais', 'autre_frais_details'] or field.startswith('autre_frais.')
                for field in expand_fields
            )
            
            if should_expand:
                return ProformaAutreFraisExpandSerializer(autre_frais_data, many=True).data
        
        return autre_frais_data
    
    def get_extension_materiels(self, obj):
        extension_materiels = StarlinkProformaExtension.objects.filter(id_proformat_client=obj)
        extension_materiels_data = [{'materiel_id': a.materiel_id.materiel_id if a.materiel_id else None, 'montant': a.montant, 'quantite': a.quantite} for a in extension_materiels]
        
        # Check if expand is requested
        request = self.context.get('request')
        if request and 'expand' in request.query_params:
            expand_param = request.query_params.get('expand', '')
            expand_fields = [field.strip() for field in expand_param.split(',')]
            
            should_expand = any(
                field in ['extension_materiels', 'extensions', 'materiel_details'] or field.startswith('extension_materiels.') or field.startswith('extensions.')
                for field in expand_fields
            )
            
            if should_expand:
                return ProformaExtensionExpandSerializer(extension_materiels_data, many=True).data
        
        return extension_materiels_data