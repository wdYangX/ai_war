from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import Permission, Group
from django.contrib.sessions.models import Session
from .models import Platform, APIKeyLog, SystemSetting, User


class SessionAdmin(admin.ModelAdmin):
    list_display = ("session_key", "user", "expire_date", "session_data_preview")
    readonly_fields = ("session_key", "session_data_preview", "expire_date")
    ordering = ("-expire_date",)

    def user(self, obj):
        """Hiển thị user đang đăng nhập nếu có"""
        data = obj.get_decoded()
        return data.get("_auth_user_id", "Anonymous")

    def session_data_preview(self, obj):
        """Hiển thị dữ liệu session"""
        return str(obj.get_decoded())[:100]

    user.short_description = "User ID"
    session_data_preview.short_description = "Session Data"


@admin.register(Platform)
class PlatformAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "api_key", "description", "quota", "used_calls", "remaining_quota", "created_at", "updated_at")
    search_fields = ("name", "api_key")
    readonly_fields = ("api_key", "used_calls")
    ordering = ("-created_at",)


@admin.register(APIKeyLog)
class APIKeyLogAdmin(admin.ModelAdmin):
    list_display = ("platform", "endpoint", "method", "status_code", "timestamp")
    list_filter = ("platform", "status_code", "method")


@admin.register(SystemSetting)
class SystemSettingAdmin(admin.ModelAdmin):
    list_display = ("key", "value")


class CustomUserAdmin(BaseUserAdmin):
    fieldsets = BaseUserAdmin.fieldsets + (
        ("Extra Info", {"fields": ("api_token",)}),
    )
    list_display = ("id", "username", "email", "is_staff", "is_active", "api_token")
    search_fields = ("username", "email", "api_token")
    ordering = ("id",)


admin.site.register(User, CustomUserAdmin)
admin.site.register(Permission)
admin.site.register(Session, SessionAdmin)
