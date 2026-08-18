from django.contrib import admin

from .models import Lugar


@admin.register(Lugar)
class LugarAdmin(admin.ModelAdmin):
    list_display = ("nombre", "tipo", "localidad", "activo")
    search_fields = ("nombre",)
    list_filter = ("tipo", "activo")
