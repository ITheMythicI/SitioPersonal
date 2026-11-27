from django.urls import path
from .views import (
    VistaPaginaInicio,
    VistaPaginaAcercaDe,
    VistaPaginaProyectos,
    VistaPaginaCuadrado,
)

urlpatterns = [
    path("", VistaPaginaInicio.as_view(), name="inicio"),
    path("acercade/", VistaPaginaAcercaDe.as_view(), name="acercade"),
    path("proyectos/", VistaPaginaProyectos.as_view(), name="proyectos"),
    path("cuadrado/<int:numero>/", VistaPaginaCuadrado.as_view(), name="cuadrado"),
]
