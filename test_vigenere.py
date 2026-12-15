"""Testes da cifra. Rodar com: python -m unittest"""

import unittest

from vigenere import criptografar, descriptografar, passo_a_passo, validar_chave


class TestVigenere(unittest.TestCase):
    def test_exemplo_do_readme(self):
        self.assertEqual(criptografar("OI", "SOL"), "GW")

    def test_exemplo_da_historia(self):
        # Capítulo 4: com a chave LIMAO, EEEEE vira PMQES
        self.assertEqual(criptografar("EEEEE", "LIMAO"), "PMQES")

    def test_ida_e_volta(self):
        mensagem = "Ataque ao amanhecer, 5h30!"
        cifrada = criptografar(mensagem, "limao")
        self.assertNotEqual(cifrada, mensagem)
        self.assertEqual(descriptografar(cifrada, "LIMAO"), mensagem)

    def test_mantem_minusculas_espacos_e_pontuacao(self):
        self.assertEqual(criptografar("oi, oi", "SOL"), "gw, za")

    def test_chave_so_avanca_em_letras(self):
        self.assertEqual(criptografar("O I", "SOL"), criptografar("OI", "SOL")[0] + " W")

    def test_acentos_ficam_como_estao(self):
        self.assertEqual(criptografar("é", "B"), "é")

    def test_validar_chave(self):
        self.assertTrue(validar_chave("sol"))
        self.assertFalse(validar_chave(""))
        self.assertFalse(validar_chave("SOL 2"))
        self.assertFalse(validar_chave("AÇÃO"))

    def test_passo_a_passo(self):
        linhas = passo_a_passo("OI", "SOL")
        self.assertIn("14 + 18 = 32", linhas[0])
        self.assertIn("22 % 26 = 22", linhas[1])


if __name__ == "__main__":
    unittest.main()
