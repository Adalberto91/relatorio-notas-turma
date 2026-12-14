import unittest
from notas import situacao, gerar_relatorio, ler_notas


class TestNotas(unittest.TestCase):
    def test_situacao(self):
        self.assertEqual(situacao(8.0), "Aprovado")
        self.assertEqual(situacao(5.0), "Recuperacao")
        self.assertEqual(situacao(2.0), "Reprovado")

    def test_exemplo(self):
        estudantes = ler_notas("dados_exemplo.csv")
        self.assertEqual(len(estudantes), 6)
        relatorio = gerar_relatorio(estudantes)
        self.assertIn("Media da turma", relatorio)
        self.assertIn("Joao Pedro", relatorio)


if __name__ == "__main__":
    unittest.main()
