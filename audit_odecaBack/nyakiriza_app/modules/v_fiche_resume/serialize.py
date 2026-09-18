from rest_flex_fields import FlexFieldsModelSerializer
from .models import VFicheResume


class VFicheResumeSerializer(FlexFieldsModelSerializer):

    class Meta:
        model = VFicheResume
        fields = "__all__"