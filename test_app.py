import unittest
from app import saludo

class TestApp(unittest.TestCase):
    def test_saludo(self):
        self.assertEqual(saludo("Duoc"), "Hola, Duoc! Pipeline DevSecOps operativo.")

if __name__ == "__main__":
    unittest.main()
