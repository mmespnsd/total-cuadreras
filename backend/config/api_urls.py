from django.urls import include, path
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView,
)

router = DefaultRouter()

urlpatterns = [
    path("auth/login/", TokenObtainPairView.as_view(), name="auth-login"),
    path("auth/refresh/", TokenRefreshView.as_view(), name="auth-refresh"),
    path("auth/verify/", TokenVerifyView.as_view(), name="auth-verify"),
]

for app in [
    "geografia",
    "lugares",
    "personas",
    "caballos",
    "eventos",
    "carreras",
    "contenido",
    "configuracion",
]:
    urlpatterns.append(path("", include(f"apps.{app}.urls", namespace=f"api-{app}")))

urlpatterns += router.urls
