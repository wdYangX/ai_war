# apps/war/models/platform.py
import secrets
from django.db import models
from .model_base import CommonModel

class Platform(CommonModel):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=255, unique=True, verbose_name="Team Name")
    description = models.TextField(blank=True, null=True, verbose_name="Description")
    api_key = models.CharField(max_length=512, unique=True, verbose_name="API Key")
    quota = models.IntegerField(default=1000, verbose_name="Quota (calls)")  # Số lần call tối đa
    used_calls = models.IntegerField(default=0, verbose_name="Used Calls")

    def save(self, *args, **kwargs):
        if not self.api_key:
            self.api_key = secrets.token_hex(32)
        super().save(*args, **kwargs)

    @property
    def remaining_quota(self):
        return max(0, self.quota - self.used_calls)

    def __str__(self):
        return f"{self.name} ({self.remaining_quota} left)"


class APIKeyLog(CommonModel):
    id = models.BigAutoField(primary_key=True)
    platform = models.ForeignKey(Platform, on_delete=models.CASCADE, related_name="logs")
    endpoint = models.CharField(max_length=255)
    method = models.CharField(max_length=10)
    status_code = models.IntegerField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.platform.name} - {self.endpoint} ({self.status_code})"

