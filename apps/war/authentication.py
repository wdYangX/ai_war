from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed
from apps.war.models_common import Platform

class APIKeyAuthentication(BaseAuthentication):
    def authenticate(self, request):
        api_key = request.headers.get("X-API-Key")
        if not api_key:
            raise AuthenticationFailed("API key required")

        try:
            platform = Platform.objects.get(api_key=api_key)
        except Platform.DoesNotExist:
            raise AuthenticationFailed("Invalid API key")

        if platform.remaining_quota <= 0:
            raise AuthenticationFailed("Quota exceeded")

        # update usage
        platform.used_calls += 1
        platform.save()

        return (platform, None)   # user=platform, auth=None
