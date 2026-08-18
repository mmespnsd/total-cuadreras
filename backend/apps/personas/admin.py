from django.contrib import admin

from .models import Jockey, Propietario, Cuidador, Stud


class PersonaAdmin(admin.ModelAdmin):
    search_fields = ("nombre",)
    prepopulated_fields = {"slug": ("nombre",)}
    list_filter = ("activo",)


admin.site.register(Jockey, PersonaAdmin)
admin.site.register(Propietario, PersonaAdmin)
admin.site.register(Cuidador, PersonaAdmin)
admin.site.register(Stud, PersonaAdmin)
