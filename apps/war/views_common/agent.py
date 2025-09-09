from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import SessionAuthentication

from ..authentication import APIKeyAuthentication
from ..services.agent_service import AgentService
from ..signals import api_called


class AgentConversationView(APIView):
    """
    Proxy API to call the external Agent server with API key verification.
    """
    authentication_classes = [APIKeyAuthentication]
    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(
        operation_description="Forward a conversation payload to the Agent server. Requires X-API-KEY header.",
        manual_parameters=[
            openapi.Parameter(
                "X-API-KEY",
                openapi.IN_HEADER,
                description="API key issued to the team (Platform)",
                type=openapi.TYPE_STRING,
                required=True,
            )
        ],
        request_body=openapi.Schema(
            type=openapi.TYPE_OBJECT,
            properties={
                "agent": openapi.Schema(type=openapi.TYPE_STRING),
                "user_input": openapi.Schema(type=openapi.TYPE_STRING),
            },
            required=["agent", "user_input"],
        ),
        responses={
            200: "Agent server response",
            401: "Invalid API Key",
            403: "Quota exceeded",
            500: "Agent server error",
        },
    )
    def post(self, request, *args, **kwargs):
        platform = getattr(request, "platform", None)
        if not platform:
            return Response({"error": "Invalid or missing API key"}, status=status.HTTP_401_UNAUTHORIZED)

        if platform.remaining_quota <= 0:
            return Response({"error": "Quota exceeded"}, status=status.HTTP_403_FORBIDDEN)

        payload = request.data
        result = AgentService.call_conversation(payload)

        if "error" in result:
            response = Response(result, status=result.get("status_code", status.HTTP_500_INTERNAL_SERVER_ERROR))
        else:
            response = Response(result, status=status.HTTP_200_OK)

        # 🔥 Emit signal to log API usage
        api_called.send(sender=self.__class__, platform=platform, request=request, response=response)

        return response
