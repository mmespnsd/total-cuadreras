from django.db import models


class Sexo(models.TextChoices):
    MACHO = "M", "Macho"
    HEMBRA = "H", "Hembra"


class Caballo(models.Model):
    nombre = models.CharField(max_length=150)
    slug = models.SlugField(max_length=180, unique=True)
    sexo = models.CharField(max_length=1, choices=Sexo.choices, blank=True)
    fecha_nacimiento = models.DateField(null=True, blank=True)
    año_nacimiento = models.PositiveSmallIntegerField(null=True, blank=True)
    color = models.CharField(max_length=60, blank=True)
    padre = models.ForeignKey(
        "self",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="hijos_padre",
    )
    madre = models.ForeignKey(
        "self",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="hijos_madre",
    )
    cuidador = models.ForeignKey(
        "personas.Cuidador",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="caballos",
    )
    stud = models.ForeignKey(
        "personas.Stud",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="caballos",
    )
    propietario = models.ForeignKey(
        "personas.Propietario",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="caballos",
    )
    foto = models.ImageField(upload_to="caballos/", blank=True)
    descripcion = models.TextField(blank=True)
    activo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "caballo"
        verbose_name_plural = "caballos"
        ordering = ["nombre"]

    def __str__(self) -> str:
        return self.nombre

    @property
    def edad(self) -> int | None:
        """La edad siempre se calcula, nunca se almacena."""
        if self.fecha_nacimiento:
            from django.utils import timezone

            hoy = timezone.localdate()
            return (
                hoy.year
                - self.fecha_nacimiento.year
                - (
                    (hoy.month, hoy.day)
                    < (self.fecha_nacimiento.month, self.fecha_nacimiento.day)
                )
            )
        if self.año_nacimiento:
            from django.utils import timezone

            return timezone.localdate().year - self.año_nacimiento
        return None
