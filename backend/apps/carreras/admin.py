from django.contrib import admin

from .models import Carrera, Participacion


class ParticipacionInline(admin.TabularInline):
    model = Participacion
    extra = 0


@admin.register(Carrera)
class CarreraAdmin(admin.ModelAdmin):
    list_display = ("evento", "numero", "nombre", "distancia_metros", "estado")
    inlines = [ParticipacionInline]


@admin.register(Participacion)
class ParticipacionAdmin(admin.ModelAdmin):
    list_display = ("caballo", "carrera", "posicion", "estado", "tiempo")
    list_filter = ("estado",)
