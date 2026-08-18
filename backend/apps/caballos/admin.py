from django.contrib import admin

from .models import Caballo


@admin.register(Caballo)
class CaballoAdmin(admin.ModelAdmin):
    list_display = ("nombre", "sexo", "stud", "propietario", "activo")
    search_fields = ("nombre",)
    list_filter = ("activo", "sexo")
    prepopulated_fields = {"slug": ("nombre",)}
