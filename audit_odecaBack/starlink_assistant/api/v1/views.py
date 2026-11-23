from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from starlink_assistant.orchestration.agent import AssistantAgentService
from starlink_assistant.api.v1.permissions import IsAssistantUser
from starlink_assistant.api.v1.serialisers import (
    AssistantConversationDetailSerializer,
    AssistantConversationInputSerializer,
    AssistantConversationListSerializer,
)
from starlink_assistant.models import AssistantConversation, AssistantMessage


class AssistantQueryView(APIView):

    """
        Endpoint API REST Framework pour l'Assistant IA.
    """

    permission_classes = [IsAssistantUser]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.agent_service = AssistantAgentService()

    def post(self, request, *args, **kwargs):

        input_serializer = AssistantConversationInputSerializer(data=request.data)

        if not input_serializer.is_valid():
            return Response(
                {"status": "error", "message": input_serializer.errors},
                status=status.HTTP_400_BAD_REQUEST,
            )

        question = input_serializer.validated_data["question"]
        conversation_id = input_serializer.validated_data.get("conversation_id")
        
        if conversation_id is None:
            conversation = AssistantConversation.objects.create(
                user=request.user,
                title=question[:255],
            )
        else:
            conversation = get_object_or_404(
                AssistantConversation,
                pk=conversation_id,
                user=request.user,
            )

        AssistantMessage.objects.create(
            conversation=conversation,
            role=AssistantMessage.Role.USER,
            content=question,
        )
        
        try:
            ai_response = self.agent_service.run(
                user_question=question,
                conversation_id=conversation.pk,
                user=request.user
            )
            AssistantMessage.objects.create(
                conversation=conversation,
                role=AssistantMessage.Role.ASSISTANT,
                content=ai_response,
            )
            conversation.save(update_fields=["updated_at"])
            
            return Response(
                {
                    "status": "success",
                    "conversation_id": conversation.pk,
                    "question": question,
                    "answer": ai_response
                }, 
                status=status.HTTP_200_OK
            )
            
        except Exception as e:
            return Response(
                {"status": "error", "message": str(e)}, 
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class AssistantConversationListView(APIView):
    permission_classes = [IsAssistantUser]

    def get(self, request, *args, **kwargs):
        conversations = AssistantConversation.objects.filter(user=request.user)
        serializer = AssistantConversationListSerializer(conversations, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class AssistantConversationDetailView(APIView):
    permission_classes = [IsAssistantUser]

    def get(self, request, conversation_id, *args, **kwargs):
        conversation = get_object_or_404(
            AssistantConversation.objects.prefetch_related("messages"),
            pk=conversation_id,
            user=request.user,
        )
        serializer = AssistantConversationDetailSerializer(conversation)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, conversation_id, *args, **kwargs):
        conversation = get_object_or_404(
            AssistantConversation,
            pk=conversation_id,
            user=request.user,
        )
        conversation.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)