from django.contrib import admin

from .models import AuditLog


@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ("created_at", "actor", "accion", "objeto")
    list_filter = ("accion",)
    readonly_fields = (
        "actor",
        "accion",
        "content_type",
        "object_id",
        "detalle",
        "created_at",
    )
