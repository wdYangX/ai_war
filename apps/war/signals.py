from django.db.models.signals import m2m_changed
from django.dispatch import receiver
from django.contrib.auth.models import Group, Permission
from apps.war.models_common import Platform, APIKeyLog, User
from django.dispatch import Signal


ACTION = ["post_add", "post_remove", "post_clear"]
api_called = Signal()


@receiver(m2m_changed, sender=Group.permissions.through)
def update_user_permissions_on_group_permission_change(sender, instance, action, **kwargs):
    """
    This signal is triggered when the permissions of a Group are changed (added or removed).
    It will update the permissions for all users in that group.
    """
    if action in ACTION:
        # Get all users in the group
        users_in_group = User.objects.filter(groups=instance)

        # Iterate through all users and update their permissions
        for user in users_in_group:
            user_permissions = set()

            # Add all permissions from the group
            for group in user.groups.all():
                # Ensure to get permission IDs and not their names
                user_permissions.update(group.permissions.values_list('id', flat=True))

            # Update the permissions for the user
            user.user_permissions.set(user_permissions)
            user.save()



@receiver(api_called)
def log_api_call(sender, platform: Platform, request, response, **kwargs):
    """
    Receiver to log API calls into APIKeyLog
    """
    APIKeyLog.objects.create(
        platform=platform,
        endpoint=request.path,
        method=request.method,
        status_code=response.status_code,
    )

    # Update quota usage
    platform.used_calls += 1
    platform.save()