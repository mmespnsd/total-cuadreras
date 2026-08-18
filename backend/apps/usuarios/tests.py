import pytest
from rest_framework import status
from rest_framework.test import APIClient

from .models import Rol, Usuario


@pytest.mark.django_db
def test_crear_usuario_con_rol():
    user = Usuario.objects.create_user(
        username="editor1", password="pass1234", role=Rol.EDITOR
    )
    assert user.es_editor
    assert not user.es_administrador


@pytest.mark.django_db
def test_login_jwt_devuelve_tokens():
    Usuario.objects.create_user(username="juan", password="pass1234")
    client = APIClient()
    resp = client.post(
        "/api/v1/auth/login/",
        {"username": "juan", "password": "pass1234"},
        format="json",
    )
    assert resp.status_code == status.HTTP_200_OK
    assert "access" in resp.data
    assert "refresh" in resp.data


@pytest.mark.django_db
def test_me_requiere_autenticacion():
    client = APIClient()
    resp = client.get("/api/v1/auth/me/")
    assert resp.status_code in (status.HTTP_401_UNAUTHORIZED, status.HTTP_404_NOT_FOUND)
