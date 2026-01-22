from django.shortcuts import render
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from .models import *
from .serializers import *
from .filters import *
