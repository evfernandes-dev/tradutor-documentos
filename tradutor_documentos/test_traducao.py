import unittest
from unittest.mock import patch

from traducao import dividir_texto, traduzir_texto


class TraducaoTest(unittest.TestCase):
    def test_prioriza_frase_antes_de_palavra(self):
        self.assertEqual(dividir_texto("Olá! Como vai?", 10), ["Olá!", " Como vai?"])
        self.assertEqual(dividir_texto("Oi! Depois", 3)[0], "Oi!")
        self.assertEqual(dividir_texto("um dois três", 6)[0], "um ")
        self.assertEqual(dividir_texto("abcdefgh", 3), ["abc", "def", "gh"])
