from django.contrib import admin

from .models import Evento


@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):
    list_display = ("nombre", "fecha", "lugar", "estado", "moderacion", "publicado")
    search_fields = ("nombre",)
    list_filter = ("estado", "moderacion", "publicado")
    prepopulated_fields = {"slug": ("nombre",)}
