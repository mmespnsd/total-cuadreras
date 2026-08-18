from django.contrib import admin

from .models import Video


@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ("titulo", "plataforma", "evento", "carrera", "caballo", "activo")
    search_fields = ("titulo",)
    list_filter = ("plataforma", "activo")
