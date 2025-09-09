from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from apps.war.models_common.user import User

# Define default groups and permissions
DEFAULT_GROUPS = {
    "ADMIN": {
        "description": "Administrator",
        "permissions": Permission.objects.all()
    },
    "USER": {
        "description": "Regular User",
        "permissions": Permission.objects.filter(codename__in=["view_dashboard", "change_profile"])
    }
}

USER = 'admin'
ADMIN_EMAIL = f"{USER}@example.com"  # Replace with your admin email
ADMIN_PASSWORD = "admin"  # Change admin password


class Command(BaseCommand):
    help = "Create default groups, assign permissions, and create admin user"

    def handle(self, *args, **kwargs):
        # 1️⃣ Create Groups (Django default groups)
        for group_name, group_data in DEFAULT_GROUPS.items():
            group, created = Group.objects.get_or_create(name=group_name)
            if created:
                self.stdout.write(self.style.SUCCESS(f"✅ Created group: {group_name}"))
            else:
                self.stdout.write(self.style.WARNING(f"⚠️ Group already exists: {group_name}"))

            # Assign permissions to the group
            group.permissions.set(group_data["permissions"])
            group.save()

        self.stdout.write(self.style.SUCCESS("✅ Default groups and permissions have been synchronized."))

        # 2️⃣ Create Admin User if not exists
        if not User.objects.filter(email=ADMIN_EMAIL).exists():
            admin_user = User.objects.create_superuser(email=ADMIN_EMAIL, username=USER, password=ADMIN_PASSWORD)

            # Only add the admin user to the 'admin' group
            admin_group = Group.objects.get(name="ADMIN")
            admin_user.groups.add(admin_group)

            admin_user.is_staff = True  # Grant access to Django Admin
            admin_user.is_superuser = True  # Full admin privileges
            admin_user.save()

            self.stdout.write(self.style.SUCCESS(f"✅ Created admin user: {ADMIN_EMAIL}"))
        else:
            self.stdout.write(self.style.WARNING(f"⚠️ Admin user already exists: {ADMIN_EMAIL}"))

        self.stdout.write(self.style.SUCCESS("✅ Default groups and admin user setup completed!"))
