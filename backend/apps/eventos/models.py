from django.db import models


class EstadoEvento(models.TextChoices):
    BORRADOR = "BORRADOR", "Borrador"
    PUBLICADO = "PUBLICADO", "Publicado"
    FINALIZADO = "FINALIZADO", "Finalizado"
    CANCELADO = "CANCELADO", "Cancelado"


class EstadoModeracion(models.TextChoices):
    PENDIENTE = "PENDIENTE", "Pendiente"
    APROBADO = "APROBADO", "Aprobado"
    RECHAZADO = "RECHAZADO", "Rechazado"


class Evento(models.Model):
    nombre = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True)
    fecha = models.DateField(null=True, blank=True)
    hora = models.TimeField(null=True, blank=True)
    lugar = models.ForeignKey(
        "lugares.Lugar",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="eventos",
    )
    descripcion = models.TextField(blank=True)
    estado = models.CharField(
        max_length=20, choices=EstadoEvento.choices, default=EstadoEvento.BORRADOR
    )
    moderacion = models.CharField(
        max_length=20,
        choices=EstadoModeracion.choices,
        default=EstadoModeracion.PENDIENTE,
    )
    imagen = models.ImageField(upload_to="eventos/", blank=True)
    publicado = models.BooleanField(default=False)
    creado_por = models.ForeignKey(
        "usuarios.Usuario",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="eventos_creados",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "evento"
        verbose_name_plural = "eventos"
        ordering = ["-fecha", "nombre"]

    def __str__(self) -> str:
        return self.nombre
