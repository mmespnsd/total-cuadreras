from django.contrib import admin

from .models import Provincia, Localidad


@admin.register(Provincia)
class ProvinciaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "codigo", "activo")
    search_fields = ("nombre",)


@admin.register(Localidad)
class LocalidadAdmin(admin.ModelAdmin):
    list_display = ("nombre", "provincia", "activo")
    search_fields = ("nombre",)
    list_filter = ("provincia",)
