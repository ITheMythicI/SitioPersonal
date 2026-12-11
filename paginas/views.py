from django.views.generic import TemplateView


class VistaPaginaInicio(TemplateView):
    template_name = "paginas/inicio.html"


class VistaPaginaAcercaDe(TemplateView):
    template_name = "paginas/acercade.html"

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto["nombre"] = "Erick Gabriel Pérez Castro"
        contexto["edad"] = 23
        return contexto


class VistaPaginaProyectos(TemplateView):
    template_name = "paginas/proyectos.html"

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto["proyectos"] = [
            {
                "nombre": "Sitio Personal",
                "descripcion": "Sitio web modular con vistas basadas en clases y herencia de plantillas.",
                "tecnologias": "Django, HTML5, CSS3, Gunicorn, Nginx",
            },
            {
                "nombre": "Tablero de Mensajes",
                "descripcion": "Aplicación web con base de datos para registrar y consultar publicaciones.",
                "tecnologias": "Django ORM, SQLite/PostgreSQL, Admin",
            },
            {
                "nombre": "Blog y Periódico",
                "descripcion": "Plataforma completa de artículos con autenticación, permisos y comentarios.",
                "tecnologias": "Django Auth, Bootstrap, SMTP",
            },
        ]
        return contexto


class VistaPaginaCuadrado(TemplateView):
    template_name = "paginas/cuadrado.html"

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        numero = self.kwargs.get("numero", 0)
        contexto["numero"] = numero
        contexto["cuadrado"] = numero ** 2
        return contexto
