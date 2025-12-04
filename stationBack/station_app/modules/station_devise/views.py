from .serialisers import I_station_deviseSerializers
from rest_flex_fields.views import FlexFieldsModelViewSet
from .models import station_devise
class station_deviseAPIView(FlexFieldsModelViewSet):
    queryset = station_devise.objects.all().order_by('description')
    serializer_class = I_station_deviseSerializers