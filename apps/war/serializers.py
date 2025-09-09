from rest_framework import serializers
from .models import Platform, APIKeyLog


class PlatformSerializer(serializers.ModelSerializer):
    class Meta:
        model = Platform
        fields = ["id", "name", "description", "api_key", "quota", "used_calls", "remaining_quota"]


class APIKeyLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = APIKeyLog
        fields = "__all__"
