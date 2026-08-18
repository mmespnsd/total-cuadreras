from django.db import models


class Configuracion(models.Model):
    clave = models.SlugField(max_length=80, unique=True)
    valor = models.TextField(blank=True)
    descripcion = models.CharField(max_length=255, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "configuración"
        verbose_name_plural = "configuraciones"

    def __str__(self) -> str:
        return f"{self.clave} = {self.valor}"

    @classmethod
    def get_bool(cls, clave: str, default: bool = False) -> bool:
        valor = cls.objects.filter(clave=clave).values_list("valor", flat=True).first()
        if valor is None:
            return default
        return str(valor).strip().lower() in {"1", "true", "si", "yes"}
