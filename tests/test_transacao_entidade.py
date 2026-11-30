from decimal import Decimal

import pytest

from domain.transacao_entidade import Transacao


class TestCriarTransacao:
    def test_cria_transacao_com_dados_validos(self):
        transacao = Transacao("01/01/2024", 1500.5, "Entrada", "Salário")

        assert transacao.id == 1
        assert transacao.data == "01/01/2024"
        assert transacao.valor == Decimal("1500.50")
        assert transacao.tipo == "Entrada"
        assert transacao.descricao == "Salário"

    def test_normaliza_o_tipo_ao_criar(self):
        transacao = Transacao.criar_transacao(
            "10/05/2024", 99.9, "  saÍda  ", "Mercado"
        )

        assert transacao.tipo == "Saida"

    def test_converte_o_valor_para_decimal(self):
        transacao = Transacao("01/01/2024", 0.1, "Entrada", "Centavos")

        assert transacao.valor == Decimal("0.1")

    def test_ids_sao_sequenciais(self):
        primeira = Transacao("01/01/2024", 10, "Entrada", "A")
        segunda = Transacao("02/01/2024", 20, "Saida", "B")
        terceira = Transacao("03/01/2024", 30, "Entrada", "C")

        assert [primeira.id, segunda.id, terceira.id] == [1, 2, 3]
        assert Transacao.ultimo_id == 3

    @pytest.mark.parametrize(
        ("data", "mensagem"),
        [
            ("31/02/2024", "Data inválida. Use o formato dd/mm/aaaa."),
            ("2024-01-01", "Data inválida. Use o formato dd/mm/aaaa."),
            (None, "Data inválida. Use o formato dd/mm/aaaa."),
        ],
    )
    def test_levanta_erro_para_data_invalida(self, data, mensagem):
        with pytest.raises(ValueError, match=mensagem):
            Transacao(data, 100, "Entrada", "Teste")

    @pytest.mark.parametrize("valor", [0, -10, True, "100", None])
    def test_levanta_erro_para_valor_invalido(self, valor):
        with pytest.raises(ValueError, match="maior que zero"):
            Transacao("01/01/2024", valor, "Entrada", "Teste")

    @pytest.mark.parametrize("tipo", ["receita", "", None, 10])
    def test_levanta_erro_para_tipo_invalido(self, tipo):
        with pytest.raises(ValueError, match="Tipo inválido. Use Entrada ou Saida."):
            Transacao("01/01/2024", 100, tipo, "Teste")

    def test_nao_incrementa_o_id_quando_os_dados_sao_invalidos(self):
        with pytest.raises(ValueError):
            Transacao("01/01/2024", 0, "Entrada", "Teste")

        assert Transacao.ultimo_id == 0


class TestAtualizarTransacao:
    def test_atualiza_todos_os_campos(self):
        transacao = Transacao("01/01/2024", 100, "Entrada", "Antiga")

        transacao.atualizar("02/02/2024", 250.75, "saida", "Nova")

        assert transacao.data == "02/02/2024"
        assert transacao.valor == Decimal("250.75")
        assert transacao.tipo == "Saida"
        assert transacao.descricao == "Nova"
        assert transacao.id == 1

    def test_mantem_os_dados_quando_a_atualizacao_e_invalida(self):
        transacao = Transacao("01/01/2024", 100, "Entrada", "Original")

        with pytest.raises(ValueError):
            transacao.atualizar("data-invalida", 500, "Saida", "Nova")

        assert transacao.data == "01/01/2024"
        assert transacao.valor == Decimal("100")
        assert transacao.tipo == "Entrada"
        assert transacao.descricao == "Original"

    def test_mantem_os_dados_quando_o_valor_e_invalido(self):
        transacao = Transacao("01/01/2024", 100, "Entrada", "Original")

        with pytest.raises(ValueError):
            transacao.atualizar("02/02/2024", -5, "Saida", "Nova")

        assert transacao.valor == Decimal("100")
        assert transacao.descricao == "Original"
