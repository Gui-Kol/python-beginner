from decimal import Decimal

import pytest

from adapters.console.adicionar_transacao import AdicionarTransacao


@pytest.fixture
def responder(monkeypatch):
    def _responder(*respostas):
        respostas = iter(respostas)
        monkeypatch.setattr("builtins.input", lambda *_: next(respostas))

    return _responder


class TestAdicionar:
    def test_cria_transacao_com_dados_validos(self, responder):
        responder("01/01/2024", "1.500,50", "saida", "  Mercado  ")

        transacao = AdicionarTransacao().adicionar()

        assert transacao.id == 1
        assert transacao.data == "01/01/2024"
        assert transacao.valor == Decimal("1500.50")
        assert transacao.tipo == "Saida"
        assert transacao.descricao == "Mercado"

    def test_repete_a_leitura_quando_os_dados_sao_invalidos(self, capsys, responder):
        responder(
            "data-ruim",    # data inválida
            "01/01/2024",   # data válida
            "abc",          # valor inválido
            "10",           # valor válido
            "tipo-ruim",    # tipo inválido
            "entrada",      # tipo válido
            "",             # descrição opcional
        )

        transacao = AdicionarTransacao().adicionar()

        saida = capsys.readouterr().out
        assert "Data inválida! Use o formato dd/mm/aaaa." in saida
        assert "Valor inválido! Digite apenas números." in saida
        assert "Tipo inválido! Digite apenas Entrada ou Saída." in saida
        assert transacao.data == "01/01/2024"
        assert transacao.valor == Decimal("10")
        assert transacao.tipo == "Entrada"
        assert transacao.descricao == ""

    def test_aceita_tipo_com_acento_e_caixa_alta(self, responder):
        responder("01/01/2024", "50", "SAÍDA", "Cinema")

        transacao = AdicionarTransacao().adicionar()

        assert transacao.tipo == "Saida"
