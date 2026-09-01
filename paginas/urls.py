# paginas/urls.py

from django.urls import path
from .views import vista_pagina_inicio, vista_pagina_acercade

urlpatterns = [
    path('', vista_pagina_inicio),
    path('acercade/', vista_pagina_acercade),
]