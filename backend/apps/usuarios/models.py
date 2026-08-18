from django.contrib.auth.models import AbstractUser
from django.db import models


class Rol(models.TextChoices):
    ADMINISTRADOR = "ADMINISTRADOR", "Administrador"
    EDITOR = "EDITOR", "Editor"
    USUARIO = "USUARIO", "Usuario"


class Usuario(AbstractUser):
    role = models.CharField(
        max_length=20,
        choices=Rol.choices,
        default=Rol.USUARIO,
        verbose_name="rol",
    )

    class Meta:
        verbose_name = "usuario"
        verbose_name_plural = "usuarios"

    def __str__(self) -> str:
        return f"{self.username} ({self.get_role_display()})"

    @property
    def es_administrador(self) -> bool:
        return self.role == Rol.ADMINISTRADOR

    @property
    def es_editor(self) -> bool:
        return self.role in {Rol.ADMINISTRADOR, Rol.EDITOR}
