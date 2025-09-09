from django.apps import AppConfig

class WarConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.war'  # correct app path

    def ready(self):
        import apps.war.signals  # ✅ use full path from project root
