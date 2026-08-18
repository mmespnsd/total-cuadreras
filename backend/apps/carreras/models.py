from django.db import models


class EstadoCarrera(models.TextChoices):
    PROGRAMADA = "PROGRAMADA", "Programada"
    EN_CURSO = "EN_CURSO", "En curso"
    FINALIZADA = "FINALIZADA", "Finalizada"
    CANCELADA = "CANCELADA", "Cancelada"


class EstadoParticipacion(models.TextChoices):
    PARTICIPO = "PARTICIPO", "Participó"
    NO_PARTICIPO = "NO_PARTICIPO", "No participó"
    RETIRADO = "RETIRADO", "Retirado"
    DESCALIFICADO = "DESCALIFICADO", "Descalificado"


class Carrera(models.Model):
    evento = models.ForeignKey(
        "eventos.Evento", on_delete=models.CASCADE, related_name="carreras"
    )
    numero = models.PositiveSmallIntegerField()
    nombre = models.CharField(max_length=200, blank=True)
    distancia_metros = models.PositiveSmallIntegerField(null=True, blank=True)
    premio_total = models.DecimalField(
        max_digits=12, decimal_places=2, null=True, blank=True
    )
    cuota_inscripcion = models.DecimalField(
        max_digits=10, decimal_places=2, null=True, blank=True
    )
    hora = models.TimeField(null=True, blank=True)
    estado = models.CharField(
        max_length=20, choices=EstadoCarrera.choices, default=EstadoCarrera.PROGRAMADA
    )
    observaciones = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "carrera"
        verbose_name_plural = "carreras"
        ordering = ["evento", "numero"]
        constraints = [
            models.UniqueConstraint(
                fields=["evento", "numero"], name="uniq_evento_numero"
            )
        ]

    def __str__(self) -> str:
        return f"{self.evento} - Carrera {self.numero}"


class Participacion(models.Model):
    """Participación de un caballo en una carrera, con snapshot histórico."""

    carrera = models.ForeignKey(
        "carreras.Carrera", on_delete=models.CASCADE, related_name="participaciones"
    )
    caballo = models.ForeignKey(
        "caballos.Caballo",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="participaciones",
    )
    jockey = models.ForeignKey(
        "personas.Jockey",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="participaciones",
    )
    stud = models.ForeignKey(
        "personas.Stud",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="participaciones",
    )
    propietario = models.ForeignKey(
        "personas.Propietario",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="participaciones",
    )
    cuidador = models.ForeignKey(
        "personas.Cuidador",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="participaciones",
    )
    numero_participante = models.PositiveSmallIntegerField(null=True, blank=True)
    peso = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True)
    estado = models.CharField(
        max_length=20,
        choices=EstadoParticipacion.choices,
        default=EstadoParticipacion.PARTICIPO,
    )
    posicion = models.PositiveSmallIntegerField(null=True, blank=True)
    tiempo = models.DecimalField(max_digits=8, decimal_places=3, null=True, blank=True)
    observacion = models.TextField(blank=True)

    nombre_caballo_snapshot = models.CharField(max_length=150, blank=True)
    jockey_snapshot = models.CharField(max_length=150, blank=True)
    stud_snapshot = models.CharField(max_length=150, blank=True)
    propietario_snapshot = models.CharField(max_length=150, blank=True)
    cuidador_snapshot = models.CharField(max_length=150, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "participación"
        verbose_name_plural = "participaciones"
        ordering = ["carrera", "posicion"]

    def __str__(self) -> str:
        return f"{self.caballo or self.nombre_caballo_snapshot} en {self.carrera}"

    def save(self, *args, **kwargs) -> None:
        if not self.nombre_caballo_snapshot and self.caballo:
            self.nombre_caballo_snapshot = self.caballo.nombre
        if not self.jockey_snapshot and self.jockey:
            self.jockey_snapshot = self.jockey.nombre
        if not self.stud_snapshot and self.stud:
            self.stud_snapshot = self.stud.nombre
        if not self.propietario_snapshot and self.propietario:
            self.propietario_snapshot = self.propietario.nombre
        if not self.cuidador_snapshot and self.cuidador:
            self.cuidador_snapshot = self.cuidador.nombre
        super().save(*args, **kwargs)
