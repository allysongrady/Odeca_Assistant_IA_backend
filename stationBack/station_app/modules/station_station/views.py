from datetime import date
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import I_station_stationSerializers
from .models import station_station
from django.db.models import Max

class station_stationAPIView(FlexFieldsModelViewSet):
    queryset = station_station.objects.all().order_by('-id')
    serializer_class = I_station_stationSerializers

    def perform_create(self, serializer):
        # 1️⃣ Récupérer le dernier ID existant
        last_id = station_station.objects.aggregate(max_id=Max('id'))["max_id"]
        next_id = (last_id + 1) if last_id else 1  # Si aucune donnée en DB, commence à 1

        # 2️⃣ Construire le code
        year = date.today().strftime("%y")
        month = date.today().strftime("%m")
        day= date.today().strftime("%d")
        code_societe = f"UID{day}{month}{year}{next_id:04d}"

        # 3️⃣ Enregistrer l'objet
        serializer.save(code_societe=code_societe)








        # admin_user.objects.create(
        #     nom=serializer['nom'],
        #     email=serializer['email_contact'],
        #     first_name=serializer['nom_responsable'],
        # )

 