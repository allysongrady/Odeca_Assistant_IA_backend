from .models import starlink_installation_raison_migration
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import I_StarlinkInstallationRaisonMigrationSerializer
from cafe_app.utils import CustomPagination

class StarlinkInstallationRaisonMigrationAPIView(FlexFieldsModelViewSet):
    queryset = starlink_installation_raison_migration.objects.all().order_by('raison_migration_id')
    serializer_class = I_StarlinkInstallationRaisonMigrationSerializer
    pagination_class = CustomPagination