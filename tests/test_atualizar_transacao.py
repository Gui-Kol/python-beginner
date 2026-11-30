from decimal import Decimal

import pytest

from adapters.console.atualizar_transacao import AtualizarTransacao
from domain.transacao_entidade import Transacao


@pytest.fixture
def responder(monkeypatch):
    def _responder(*respostas):
        respostas = iter(respostas)
        monkeypatch.setattr("builtins.input", lambda *_: next(respostas))

    return _responder


@pytest.fixture
def transacao():
    return Transacao("01/01/2024", 100, "Entrada", "Original")


class TestAtualizar:
    def test_informa_quando_nao_ha_transacoes(self, capsys):
        AtualizarTransacao().atualizar([])

        assert "Nenhuma transação cadastrada." in capsys.readouterr().out

    def test_cancela_quando_o_id_e_vazio(self, capsys, responder, transacao):
        responder("")

        AtualizarTransacao().atualizar([transacao])

        assert "Operação cancelada." in capsys.readouterr().out
        assert transacao.descricao == "Original"

    def test_atualiza_todos_os_campos(self, capsys, responder, transacao):
        responder("1", "02/02/2024", "250,75", "saida", "Nova descrição")

        AtualizarTransacao().atualizar([transacao])

        saida = capsys.readouterr().out
        assert "ID: 1 | Original | R$ 100,00 | Entrada" in saida
        assert "Transação atualizada com sucesso!" in saida
        assert transacao.data == "02/02/2024"
        assert transacao.valor == Decimal("250.75")
        assert transacao.tipo == "Saida"
        assert transacao.descricao == "Nova descrição"

    def test_campos_vazios_mantem_os_valores_atuais(self, capsys, responder, transacao):
        responder("1", "", "", "", "")

        AtualizarTransacao().atualizar([transacao])

        assert "Transação atualizada com sucesso!" in capsys.readouterr().out
        assert transacao.data == "01/01/2024"
        assert transacao.valor == Decimal("100")
        assert transacao.tipo == "Entrada"
        assert transacao.descricao == "Original"

    def test_repete_a_leitura_quando_os_dados_sao_invalidos(self, capsys, responder, transacao):
        responder(
            "abc",          # ID inválido
            "99",           # ID não encontrado
            "1",            # ID válido
            "data-ruim",    # data inválida
            "02/02/2024",   # data válida
            "abc",          # valor inválido
            "0",            # valor inválido
            "200",          # valor válido
            "tipo-ruim",    # tipo inválido
            "entrada",      # tipo válido
            "",             # descrição mantida
        )

        AtualizarTransacao().atualizar([transacao])

        saida = capsys.readouterr().out
        assert "ID inválido! Digite um número inteiro." in saida
        assert "ID não encontrado! Tente novamente." in saida
        assert "Data inválida! Use o formato dd/mm/aaaa." in saida
        assert "Valor inválido! Digite apenas números." in saida
        assert "Tipo inválido! Digite apenas Entrada ou Saída." in saida
        assert transacao.data == "02/02/2024"
        assert transacao.valor == Decimal("200")
        assert transacao.tipo == "Entrada"
        assert transacao.descricao == "Original"
