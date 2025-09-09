from django.urls import path
from .views import AgentConversationView, CreatePlatformAPIView

urlpatterns = [
    path("platform/create/", CreatePlatformAPIView.as_view(), name="create-platform"),
    path("agent/conversation/", AgentConversationView.as_view(), name="agent-conversation"),
]
