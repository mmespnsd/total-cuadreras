from django.db import models


class TipoLugar(models.TextChoices):
    HIPODROMO = "HIPODROMO", "Hipódromo"
    PISTA = "PISTA", "Pista"
    PREDIO = "PREDIO", "Predio"
    CAMPO = "CAMPO", "Campo"
    OTRO = "OTRO", "Otro"


class Lugar(models.Model):
    nombre = models.CharField(max_length=150)
    localidad = models.ForeignKey(
        "geografia.Localidad",
        on_delete=models.PROTECT,
        related_name="lugares",
        null=True,
        blank=True,
    )
    tipo = models.CharField(
        max_length=20, choices=TipoLugar.choices, default=TipoLugar.OTRO
    )
    direccion = models.CharField(max_length=255, blank=True)
    latitud = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitud = models.DecimalField(
        max_digits=9, decimal_places=6, null=True, blank=True
    )
    descripcion = models.TextField(blank=True)
    activo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "lugar"
        verbose_name_plural = "lugares"
        ordering = ["nombre"]

    def __str__(self) -> str:
        return self.nombre
