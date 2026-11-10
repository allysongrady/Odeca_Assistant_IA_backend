from django.urls import include, path

urlpatterns = [
    path("v1/", include("starlink_assistant.api.v1.urls")),
]
