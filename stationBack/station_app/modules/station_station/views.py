from datetime import date
from django.db.models import Max
from .models import station_station
from .serialisers import I_station_stationSerializers
from rest_framework.exceptions import ValidationError
from rest_flex_fields.views import FlexFieldsModelViewSet
from mixin import DynamicExpandMixin,CustomPagination

class station_stationAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = station_station.objects.all().order_by('-id')
    serializer_class = I_station_stationSerializers
    pagination_class=CustomPagination

    def perform_create(self, serializer):
        description = serializer.validated_data.get("description")
        if station_station.objects.filter(description=description).exists():
            raise ValidationError({"detail": "Cette description existe déjà dans le système.","status": 400})

        last_id = station_station.objects.aggregate(max_id=Max('id'))["max_id"]
        next_id = (last_id + 1) if last_id else 1
        code_numero = str(next_id).zfill(4)

        today = date.today()
        code = f"UID{today.strftime('%d')}{today.strftime('%m')}{code_numero}"
        serializer.save(code=code)








        # admin_user.objects.create(
        #     nom=serializer['nom'],
        #     email=serializer['email_contact'],
        #     first_name=serializer['nom_responsable'],
        # )

 