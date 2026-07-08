import unittest
from validar_ip import es_ip_valida

class TestValidarIP(unittest.TestCase):

    def test_ip_valida(self):
        """Caso 1: IP estándar completamente válida"""
        self.assertTrue(es_ip_valida("192.168.1.1"))

    def test_ip_octeto_fuera_de_rango(self):
        """Caso 2: IP con un octeto mayor a 255"""
        self.assertFalse(es_ip_valida("192.168.256.1"))

    def test_ip_con_letras(self):
        """Caso 3: IP que contiene caracteres no numéricos"""
        self.assertFalse(es_ip_valida("192.168.1.abc"))

    def test_ip_longitud_incorrecta(self):
        """Caso 4: IP con menos de 4 octetos"""
        self.assertFalse(es_ip_valida("192.168.1"))

    def test_ip_con_ceros_a_la_izquierda(self):
        """Caso 5: IP con ceros a la izquierda en un octeto"""
        self.assertFalse(es_ip_valida("192.168.01.1"))

    def test_ip_vacia(self):
        """Caso 6: Cadena vacía"""
        self.assertFalse(es_ip_valida(""))

if __name__ == '__main__':
    unittest.main() 