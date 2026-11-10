from rest_framework import status
from rest_framework.exceptions import APIException
from rest_framework.views import exception_handler as drf_exception_handler

from assistant_ai.core.exceptions import OrchestrationError


class AssistantServiceUnavailable(APIException):
    status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    default_detail = "Le moteur IA n'est pas disponible."
    default_code = "assistant_unavailable"


def custom_exception_handler(exc, context):
    if isinstance(exc, OrchestrationError):
        exc = AssistantServiceUnavailable(str(exc))

    return drf_exception_handler(exc, context)