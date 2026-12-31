"""Confiro os cálculos com os dados que importei."""
import unittest
from dados import preparar_dados
from metricas import receita, pedidos, ticket_medio, receita_periodo, filtrar


class TestMetricas(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dados = preparar_dados()

    def test_totais(self):
        self.assertEqual(receita(self.dados), 3539134.47)
        self.assertEqual(pedidos(self.dados), 10958)
        self.assertEqual(ticket_medio(self.dados), 322.97)

    def test_periodo(self):
        janeiro = filtrar(self.dados, inicio="2019-01-01", fim="2019-01-31")
        self.assertEqual(receita_periodo(self.dados, "2019-01-01", "2019-01-31"), receita(janeiro))

    def test_vazio(self):
        self.assertEqual(ticket_medio(self.dados.iloc[:0]), 0)


if __name__ == "__main__":
    unittest.main()
