import unittest

from base_conhecimento import produtos, regras
from motor_inferencia import inferir_recomendacao

# Roda com: python -m unittest testes.py -v

class TesteSetupIdeal(unittest.TestCase):
    def test_base_carregada(self):
        self.assertGreater(len(produtos), 0)
        self.assertGreater(len(regras), 0)

    def test_recomendacao_notebook_trabalho(self):
        dados = {
            "nome": "Ana",
            "dinheiro": 4500.0,
            "mobilidade": "mobile",
            "uso": "trabalho",
        }
        res = inferir_recomendacao(dados)
        self.assertEqual(res["resultado"], "note_medio")
        self.assertIn("R1", res["regras_ativadas"])
        self.assertIn("R5", res["regras_ativadas"])
        self.assertIn("R8", res["regras_ativadas"])
        self.assertIn("R18", res["regras_ativadas"])

    def test_recomendacao_console_baixo(self):
        dados = {
            "nome": "Lucas",
            "dinheiro": 2500.0,
            "mobilidade": "fixo",
            "uso": "jogos",
        }
        res = inferir_recomendacao(dados)
        self.assertEqual(res["resultado"], "xbox_s")

    def test_orcamento_abaixo_do_minimo(self):
        dados = {
            "nome": "Maria",
            "dinheiro": 200.0,
            "mobilidade": "mobile",
            "uso": "estudos",
        }
        res = inferir_recomendacao(dados)
        self.assertEqual(res["resultado"], "nenhum")
        self.assertIn("1.800,00", res["motivo"])

    def test_bordas_orcamento(self):
        base_entrada = {"nome": "Teste", "mobilidade": "fixo", "uso": "estudos"}

        abaixo = inferir_recomendacao({**base_entrada, "dinheiro": 1799.99})
        self.assertEqual(abaixo["resultado"], "nenhum")

        no_limite_baixo = inferir_recomendacao({**base_entrada, "dinheiro": 1800.00})
        self.assertEqual(no_limite_baixo["resultado"], "pc_basico")

        fim_faixa_baixo = inferir_recomendacao({**base_entrada, "dinheiro": 3000.99})
        self.assertEqual(fim_faixa_baixo["resultado"], "pc_basico")

        inicio_faixa_medio = inferir_recomendacao({**base_entrada, "dinheiro": 3001.00})
        self.assertEqual(inicio_faixa_medio["resultado"], "pc_trabalho")

    def test_pc_gamer_orcamento_medio_retorna_nenhum(self):
        dados = {
            "nome": "Carlos",
            "dinheiro": 4500.0,
            "mobilidade": "fixo",
            "uso": "hibrido",
        }
        res = inferir_recomendacao(dados)
        self.assertEqual(res["resultado"], "nenhum")
        self.assertIn("Console", res["motivo"])


if __name__ == "__main__":
    unittest.main()