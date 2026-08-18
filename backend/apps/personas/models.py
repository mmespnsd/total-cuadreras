from django.db import models


class PersonaBase(models.Model):
    """Entidades de personas normalizables (Jockey, Propietario, Cuidador, Stud)."""

    nombre = models.CharField(max_length=150)
    slug = models.SlugField(max_length=180, unique=True)
    localidad = models.ForeignKey(
        "geografia.Localidad",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="%(class)s_localidades",
    )
    provincia = models.ForeignKey(
        "geografia.Provincia",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="%(class)s_provincias",
    )
    descripcion = models.TextField(blank=True)
    activo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True
        ordering = ["nombre"]

    def __str__(self) -> str:
        return self.nombre


class Jockey(PersonaBase):
    foto = models.ImageField(upload_to="jockeys/", blank=True)

    class Meta(PersonaBase.Meta):
        verbose_name = "jockey"
        verbose_name_plural = "jockeys"


class Propietario(PersonaBase):
    telefono = models.CharField(max_length=40, blank=True)

    class Meta(PersonaBase.Meta):
        verbose_name = "propietario"
        verbose_name_plural = "propietarios"


class Cuidador(PersonaBase):
    telefono = models.CharField(max_length=40, blank=True)

    class Meta(PersonaBase.Meta):
        verbose_name = "cuidador"
        verbose_name_plural = "cuidadores"


class Stud(PersonaBase):
    logo = models.ImageField(upload_to="studs/", blank=True)

    class Meta(PersonaBase.Meta):
        verbose_name = "stud"
        verbose_name_plural = "studs"
