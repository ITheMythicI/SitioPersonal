from django.test import SimpleTestCase


class PruebasPaginaInicio(SimpleTestCase):
    def test_url_existe_en_ubicacion_correcta(self):
        respuesta = self.client.get('/')
        self.assertEqual(respuesta.status_code, 200)


class PruebasPaginaAcercade(SimpleTestCase):
    def test_url_existe_en_ubicacion_correcta(self):
        respuesta = self.client.get('/acercade/')
        self.assertEqual(respuesta.status_code, 200)

