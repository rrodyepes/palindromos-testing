"""
test_charfun.py
Pruebas unitarias de esPalindromo() y del bucle principal de charfun.py.
Se ejecutan desde la raíz del proyecto con:
    python -m unittest discover -v
"""
import unittest
from unittest.mock import patch

from src.charfun import esPalindromo, main

# Tabla de casos (frase, resultado esperado). Para añadir una prueba nueva
# basta con añadir una tupla a la lista correspondiente.
CASOS_PALINDROMOS = [
    ("Anita lava la tina", True),
    ("A man, a plan, a canal: Panama", True),         # puntuación
    ("Átale, demoníaco Caín, o me delata", True),     # tildes
    ("Ana", True),                                    # mayúsculas
    ("   a   ", True),                                # espacios sobrantes
    ("a", True),                                      # un solo carácter
    ("12321", True),                                  # números
    ("¿Güg?", True),                                   # diéresis y signos ES
    ("¡Sé verlas al revés!", True),
    ("Dábale arroz a la zorra el abad", True),
    ("¡¡ Reconocer !!", True),
]

CASOS_NO_PALINDROMOS = [
    ("Hola mundo", False),
    ("palíndromo", False),
    ("ab", False),
    ("12345", False),
    ("Anita lava la tina.. no", False),
]

CASOS_LIMITE = [
    ("", False),              # cadena vacía
    ("   ", False),          # solo espacios
    ("¡?.,;:!", False),       # solo puntuación
]

CASOS_NO_STRING = [None, 12321, 3.14, ["ana"], ("a", "a"), {"a": 1}, True, b"ana"]


class TestEsPalindromo(unittest.TestCase):
    """Pruebas de la función esPalindromo."""

    def _comprobar(self, casos):
        for frase, esperado in casos:
            with self.subTest(frase=frase):
                self.assertEqual(esPalindromo(frase), esperado)

    def test_frases_palindromas(self):
        self._comprobar(CASOS_PALINDROMOS)

    def test_frases_no_palindromas(self):
        self._comprobar(CASOS_NO_PALINDROMOS)

    def test_casos_limite(self):
        self._comprobar(CASOS_LIMITE)

    def test_tildes_y_dieresis_equivalen_a_vocal_simple(self):
        self.assertEqual(esPalindromo("ÁéÍóÚ úÓíÉá"), True)
        self.assertEqual(esPalindromo("üa"), False)

    def test_enie_no_es_n(self):
        self.assertEqual(esPalindromo("añn"), False)
        self.assertEqual(esPalindromo("añña"), True)

    def test_entrada_no_string_lanza_typeerror(self):
        for valor in CASOS_NO_STRING:
            with self.subTest(valor=valor):
                with self.assertRaises(TypeError):
                    esPalindromo(valor)

    def test_cadena_muy_larga(self):
        mitad = "abc" * 50000
        self.assertEqual(esPalindromo(mitad + mitad[::-1]), True)
        self.assertEqual(esPalindromo(mitad + mitad), False)

    def test_no_modifica_la_entrada(self):
        frase = "Anita lava la tina"
        esPalindromo(frase)
        self.assertEqual(frase, "Anita lava la tina")


class TestMain(unittest.TestCase):
    """Pruebas del bucle interactivo simulando el teclado."""

    @patch("builtins.print")
    @patch("builtins.input", side_effect=["Ana", "Hola", "SALIR"])
    def test_bucle_pregunta_hasta_salir(self, mock_input, mock_print):
        main()
        self.assertEqual(mock_input.call_count, 3)
        mensajes = [c.args[0] for c in mock_print.call_args_list]
        self.assertEqual(mensajes, [
            "La frase es palíndroma.",
            "La frase no es palíndroma.",
            "Programa finalizado.",
        ])

    @patch("builtins.print")
    @patch("builtins.input", side_effect=["salir"])
    def test_salir_termina_inmediatamente(self, mock_input, mock_print):
        main()
        self.assertEqual(mock_input.call_count, 1)


if __name__ == "__main__":
    unittest.main()
