from django.db import models


class Provincia(models.Model):
    nombre = models.CharField(max_length=120, unique=True)
    codigo = models.CharField(max_length=10, blank=True)
    activo = models.BooleanField(default=True)

    class Meta:
        verbose_name = "provincia"
        verbose_name_plural = "provincias"
        ordering = ["nombre"]

    def __str__(self) -> str:
        return self.nombre


class Localidad(models.Model):
    provincia = models.ForeignKey(
        "geografia.Provincia", on_delete=models.PROTECT, related_name="localidades"
    )
    nombre = models.CharField(max_length=120)
    codigo = models.CharField(max_length=10, blank=True)
    activo = models.BooleanField(default=True)

    class Meta:
        verbose_name = "localidad"
        verbose_name_plural = "localidades"
        ordering = ["nombre"]
        constraints = [
            models.UniqueConstraint(
                fields=["provincia", "nombre"], name="uniq_localidad_provincia_nombre"
            )
        ]

    def __str__(self) -> str:
        return f"{self.nombre} ({self.provincia.nombre})"
