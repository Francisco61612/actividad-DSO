import unittest

from hola import saludar


class TestHola(unittest.TestCase):
    def test_saludo_por_defecto(self):
        self.assertEqual(saludar(), "Hola, Mundo!")

    def test_saludo_con_nombre(self):
        self.assertEqual(saludar("DSO"), "Hola, DSO!")


if __name__ == "__main__":
    unittest.main()
