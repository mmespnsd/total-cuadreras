import pytest

from .models import Configuracion


@pytest.mark.django_db
def test_get_bool_true():
    Configuracion.objects.create(clave="permitir_eventos_usuario", valor="true")
    assert Configuracion.get_bool("permitir_eventos_usuario") is True


@pytest.mark.django_db
def test_get_bool_false_default():
    assert Configuracion.get_bool("permitir_registro_usuario") is False
    Configuracion.objects.create(clave="permitir_registro_usuario", valor="false")
    assert Configuracion.get_bool("permitir_registro_usuario") is False
