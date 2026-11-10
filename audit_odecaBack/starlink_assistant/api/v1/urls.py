from django.urls import path

from starlink_assistant.api.v1.views import (
    AssistantConversationDetailView,
    AssistantConversationListView,
    AssistantQueryView,
)

urlpatterns = [
    path('query/', AssistantQueryView.as_view(), name='query'),
    path('conversations/', AssistantConversationListView.as_view(), name='conversation-list'),
    path('conversations/<int:conversation_id>/', AssistantConversationDetailView.as_view(), name='conversation-detail'),
]
