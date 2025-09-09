from django.contrib.auth.models import AbstractUser
from django.db import models
from .model_base import CommonModel

class User(AbstractUser, CommonModel):
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='user_set',
        blank=True,
        help_text='The groups this user belongs to.',
        verbose_name='groups',
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='user_set',
        blank=True,
        help_text='Specific permissions for this user.',
        verbose_name='user permissions',
    )
    api_token = models.CharField(max_length=300, blank=True, null=True)

    def __str__(self):
        return self.username
