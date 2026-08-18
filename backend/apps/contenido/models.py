from django.db import models


class PlataformaVideo(models.TextChoices):
    YOUTUBE = "YOUTUBE", "YouTube"
    VIMEO = "VIMEO", "Vimeo"
    OTRO = "OTRO", "Otro"


class Video(models.Model):
    titulo = models.CharField(max_length=200)
    url = models.URLField(max_length=500)
    plataforma = models.CharField(
        max_length=20, choices=PlataformaVideo.choices, default=PlataformaVideo.OTRO
    )
    evento = models.ForeignKey(
        "eventos.Evento",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="videos",
    )
    carrera = models.ForeignKey(
        "carreras.Carrera",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="videos",
    )
    caballo = models.ForeignKey(
        "caballos.Caballo",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="videos",
    )
    descripcion = models.TextField(blank=True)
    fecha_publicacion = models.DateField(null=True, blank=True)
    activo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "video"
        verbose_name_plural = "videos"
        ordering = ["-fecha_publicacion"]

    def __str__(self) -> str:
        return self.titulo
