from django.shortcuts import render
from .models import *
from .serializers import *
from .filters import *
from .modules.starlink_type_client.views import StarlinkTypeClientAPIView
from .modules.starlink_client.views import StarlinkClientAPIView
