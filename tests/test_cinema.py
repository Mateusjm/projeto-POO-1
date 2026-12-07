import unittest

from src import (
    AssentoComum,
    AssentoDBox,
    AssentoIndisponivelError,
    AssentoVIP,
    Cliente,
    SessaoCinema,
    ValorInvalidoError,
)


class TestCinema(unittest.TestCase):
    def setUp(self):
        self.sessao = SessaoCinema("Duna: Parte 2", "20:00", 40.0)
        self.sessao.adicionar_assento(AssentoComum("A1", 40.0))
        self.sessao.adicionar_assento(AssentoVIP("VIP-1", 40.0))
        self.sessao.adicionar_assento(AssentoDBox("DBOX-1", 40.0))

    def test_precos_por_tipo_e_meia_entrada(self):
        c_inteira = Cliente("Maria", possui_meia_entrada=False)
        c_meia = Cliente("João", possui_meia_entrada=True)

        ing_comum_inteira = self.sessao.vender_ingresso(c_inteira, "A1")
        ing_vip_meia = self.sessao.vender_ingresso(c_meia, "VIP-1")
        ing_dbox_inteira = self.sessao.vender_ingresso(c_inteira, "DBOX-1")

        self.assertEqual(ing_comum_inteira.calcular_valor_final(), 40.0)
        self.assertEqual(ing_vip_meia.calcular_valor_final(), 30.0)  # (40 * 1.5) * 0.5
        self.assertEqual(ing_dbox_inteira.calcular_valor_final(), 72.0)  # 40 * 1.8
        self.assertEqual(self.sessao.faturamento_total(), 142.0)

    def test_impede_reserva_em_assento_ocupado(self):
        c1 = Cliente("Ana", possui_meia_entrada=False)
        c2 = Cliente("Pedro", possui_meia_entrada=True)

        self.sessao.vender_ingresso(c1, "A1")
        with self.assertRaises(AssentoIndisponivelError):
            self.sessao.vender_ingresso(c2, "A1")

    def test_cancelamento_libera_assento_e_atualiza_faturamento(self):
        c1 = Cliente("Ana", possui_meia_entrada=False)
        self.sessao.vender_ingresso(c1, "A1")
        self.assertEqual(self.sessao.faturamento_total(), 40.0)

        self.sessao.cancelar_ingresso("A1")
        self.assertEqual(self.sessao.faturamento_total(), 0.0)
        self.assertIn("A1", [a.numero for a in self.sessao.assentos_disponiveis()])

    def test_preco_base_invalido_levanta_excecao(self):
        with self.assertRaises(ValorInvalidoError):
            AssentoComum("B1", 0.0)


if __name__ == "__main__":
    unittest.main()
