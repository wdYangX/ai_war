from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from apps.war.models_common import Platform


class CreatePlatformAPIView(APIView):
    """
    API to create a new Platform (issue API key for a team).
    """

    @swagger_auto_schema(
        operation_description="Create a new platform, issue an API key, and assign a quota for the team.",
        request_body=openapi.Schema(
            type=openapi.TYPE_OBJECT,
            properties={
                "name": openapi.Schema(type=openapi.TYPE_STRING, description="Team name"),
                "description": openapi.Schema(type=openapi.TYPE_STRING, description="Optional description", default=""),
                "quota": openapi.Schema(type=openapi.TYPE_INTEGER, description="Quota (number of API calls)", default=1000),
                "openai_params": openapi.Schema(
                    type=openapi.TYPE_OBJECT,
                    description="Default OpenAI configuration for this platform",
                    properties={
                        "model": openapi.Schema(type=openapi.TYPE_STRING, description="Model name, e.g. gpt-4o-mini"),
                        "temperature": openapi.Schema(type=openapi.TYPE_NUMBER, description="Sampling temperature", default=0.7),
                        "max_tokens": openapi.Schema(type=openapi.TYPE_INTEGER, description="Max tokens for response", default=256),
                    },
                ),
            },
            required=["name"],
        ),
        responses={
            201: openapi.Response(
                description="Platform successfully created",
                examples={
                    "application/json": {
                        "team": "team_alpha",
                        "api_key": "d9c8f44e2c4e8f39...",
                        "quota": 1000,
                        "openai_params": {"model": "gpt-4o-mini", "temperature": 0.7, "max_tokens": 256},
                    }
                },
            ),
            400: "Team already exists",
        },
    )
    def post(self, request):
        team_name = request.data.get("name")
        description = request.data.get("description", "")
        quota = request.data.get("quota", 1000)

        # Check if team already exists
        if Platform.objects.filter(name=team_name).exists():
            return Response(
                {"error": "Team already exists"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Create new platform
        platform = Platform.objects.create(
            name=team_name,
            description=description,
            quota=quota,
        )

        return Response(
            {
                "team": platform.name,
                "api_key": platform.api_key,
                "quota": platform.quota,
            },
            status=status.HTTP_201_CREATED,
        )


class CallOpenAIAPIView(APIView):
    """
    API proxy to call OpenAI using the issued API key.
    """

    @swagger_auto_schema(
        operation_description="Call OpenAI via API key. Provide `X-API-KEY` in the request header.",
        manual_parameters=[
            openapi.Parameter(
                "X-API-KEY",
                openapi.IN_HEADER,
                description="Team API key",
                type=openapi.TYPE_STRING,
                required=True,
            ),
        ],
        request_body=openapi.Schema(
            type=openapi.TYPE_OBJECT,
            properties={
                "prompt": openapi.Schema(type=openapi.TYPE_STRING, description="User input / prompt"),
            },
            required=["prompt"],
        ),
        responses={
            200: openapi.Response(
                description="OpenAI response",
                examples={
                    "application/json": {
                        "team": "team_alpha",
                        "remaining_quota": 99,
                        "response": {
                            "id": "chatcmpl-123",
                            "content": "Hello 👋"
                        }
                    }
                },
            ),
            401: "API key missing or invalid",
            403: "Quota exceeded",
        },
    )
    def post(self, request):
        api_key = request.headers.get("X-API-KEY")
        prompt = request.data.get("prompt")

        if not api_key:
            return Response({"error": "API key required"}, status=status.HTTP_401_UNAUTHORIZED)

        # TODO: Validate api_key, check quota, and forward request to OpenAI

        return Response(
            {
                "team": "team_alpha",
                "remaining_quota": 99,
                "response": {"id": "chatcmpl-123", "content": "Hello 👋"},
            },
            status=status.HTTP_200_OK,
        )
