from django.test import SimpleTestCase
from django.urls import reverse


class PruebasPaginaInicio(SimpleTestCase):
    def test_url_existe_en_ubicacion_correcta(self):
        respuesta = self.client.get("/")
        self.assertEqual(respuesta.status_code, 200)

    def test_vista_por_nombre(self):
        respuesta = self.client.get(reverse("inicio"))
        self.assertEqual(respuesta.status_code, 200)

    def test_plantillas_utilizadas(self):
        respuesta = self.client.get(reverse("inicio"))
        self.assertTemplateUsed(respuesta, "base.html")
        self.assertTemplateUsed(respuesta, "paginas/inicio.html")

    def test_contenido_plantilla(self):
        respuesta = self.client.get(reverse("inicio"))
        self.assertContains(respuesta, "Bienvenido a mi Sitio Personal")


class PruebasPaginaAcercaDe(SimpleTestCase):
    def test_url_existe_en_ubicacion_correcta(self):
        respuesta = self.client.get("/acercade/")
        self.assertEqual(respuesta.status_code, 200)

    def test_vista_por_nombre(self):
        respuesta = self.client.get(reverse("acercade"))
        self.assertEqual(respuesta.status_code, 200)

    def test_plantillas_utilizadas(self):
        respuesta = self.client.get(reverse("acercade"))
        self.assertTemplateUsed(respuesta, "base.html")
        self.assertTemplateUsed(respuesta, "paginas/acercade.html")

    def test_contenido_plantilla(self):
        respuesta = self.client.get(reverse("acercade"))
        self.assertContains(respuesta, "Acerca de mí")
        self.assertContains(respuesta, "Erick Gabriel Pérez Castro")


class PruebasPaginaProyectos(SimpleTestCase):
    def test_url_existe_en_ubicacion_correcta(self):
        respuesta = self.client.get("/proyectos/")
        self.assertEqual(respuesta.status_code, 200)

    def test_vista_por_nombre(self):
        respuesta = self.client.get(reverse("proyectos"))
        self.assertEqual(respuesta.status_code, 200)

    def test_plantillas_utilizadas(self):
        respuesta = self.client.get(reverse("proyectos"))
        self.assertTemplateUsed(respuesta, "base.html")
        self.assertTemplateUsed(respuesta, "paginas/proyectos.html")

    def test_contenido_plantilla(self):
        respuesta = self.client.get(reverse("proyectos"))
        self.assertContains(respuesta, "Mis Proyectos")
        self.assertContains(respuesta, "Sitio Personal")


class PruebasPaginaCuadrado(SimpleTestCase):
    def test_url_existe_en_ubicacion_correcta(self):
        respuesta = self.client.get("/cuadrado/7/")
        self.assertEqual(respuesta.status_code, 200)

    def test_vista_por_nombre(self):
        respuesta = self.client.get(reverse("cuadrado", kwargs={"numero": 7}))
        self.assertEqual(respuesta.status_code, 200)

    def test_calculo_cuadrado_correcto(self):
        respuesta = self.client.get(reverse("cuadrado", kwargs={"numero": 7}))
        self.assertContains(respuesta, "El cuadrado de 7 es 49")

    def test_parametro_no_numerico_retorna_404(self):
        respuesta = self.client.get("/cuadrado/abc/")
        self.assertEqual(respuesta.status_code, 404)
