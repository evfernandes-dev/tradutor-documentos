import unittest
from unittest.mock import patch

from traducao import dividir_texto, traduzir_texto


class TraducaoTest(unittest.TestCase):
    def test_prioriza_frase_antes_de_palavra(self):
        self.assertEqual(dividir_texto("Olá! Como vai?", 10), ["Olá!", " Como vai?"])
        self.assertEqual(dividir_texto("Oi! Depois", 3)[0], "Oi!")
        self.assertEqual(dividir_texto("um dois três", 6)[0], "um ")
        self.assertEqual(dividir_texto("abcdefgh", 3), ["abc", "def", "gh"])

    def test_preserva_todo_o_texto(self):
        for texto in ["", "   ", "\nAção.\r\n\tOlá!  Fim?", "1.25 kg", "x" * 3001]:
            for limite in (1, 3, 7, 3000):
                with self.subTest(limite=limite, tamanho=len(texto)):
                    partes = dividir_texto(texto, limite)
                    self.assertEqual("".join(partes), texto)
                    self.assertTrue(all(0 < len(p) <= limite for p in partes))

    def test_limite_invalido(self):
        for limite in (0, -1):
            with self.assertRaises(ValueError):
                dividir_texto("texto", limite)

    @patch("traducao.GoogleTranslator")
    def test_preserva_simbolos_sem_enviar_para_traducao(self, modelo):
        texto = "---\n...!"
        self.assertEqual(traduzir_texto(texto, "pt", "en"), texto)
        modelo.return_value.translate.assert_not_called()

    @patch("traducao.GoogleTranslator")
    def test_traducao_mantem_separadores(self, modelo):
        traduzir = modelo.return_value.translate
        traduzir.side_effect = str.upper
        texto = "oi!" + " " * 3100 + "\n\tfim "
        self.assertEqual(traduzir_texto(texto, "pt", "en"), texto.upper())
        self.assertEqual(traduzir.call_count, 2)
