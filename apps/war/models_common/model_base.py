from django.db import models


class CommonModel(models.Model):
    class Meta:
        abstract = True

    created_at = models.DateTimeField(auto_now_add=True, help_text="Timestamp when the tool setting was created")
    updated_at = models.DateTimeField(auto_now=True, help_text="Timestamp when the tool setting was last updated")
