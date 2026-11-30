import pytest

from adapters.console.deletar_transacao import DeletarTransacao
from domain.transacao_entidade import Transacao


@pytest.fixture
def responder(monkeypatch):
    def _responder(*respostas):
        respostas = iter(respostas)
        monkeypatch.setattr("builtins.input", lambda *_: next(respostas))

    return _responder


@pytest.fixture
def transacoes():
    return [
        Transacao("01/01/2024", 100, "Entrada", "Primeira"),
        Transacao("02/02/2024", 200, "Saida", "Segunda"),
    ]


class TestDeletar:
    def test_informa_quando_nao_ha_transacoes(self, capsys):
        DeletarTransacao().deletar([], [])

        assert "Nenhuma transação cadastrada." in capsys.readouterr().out

    def test_move_transacao_para_a_lixeira(self, capsys, responder, transacoes):
        lixeira = []
        responder("1")

        DeletarTransacao().deletar(transacoes, lixeira)

        saida = capsys.readouterr().out
        assert "Transação apagada com sucesso: 1" in saida
        assert len(transacoes) == 1
        assert transacoes[0].descricao == "Segunda"
        assert [t.id for t in lixeira] == [1]

    def test_informa_id_invalido(self, capsys, responder, transacoes):
        responder("abc", "")

        DeletarTransacao().deletar(transacoes, [])

        saida = capsys.readouterr().out
        assert "ID inválido! Digite um número inteiro." in saida
        assert "Operação cancelada." in saida
        assert len(transacoes) == 2

    def test_informa_quando_o_id_nao_existe(self, capsys, responder, transacoes):
        lixeira = []
        responder("99", "")

        DeletarTransacao().deletar(transacoes, lixeira)

        assert "ID não encontrado." in capsys.readouterr().out
        assert len(transacoes) == 2
        assert lixeira == []


class TestRecuperar:
    def test_informa_quando_a_lixeira_esta_vazia(self, capsys):
        DeletarTransacao().recuperar([], [])

        assert "A lixeira está vazia." in capsys.readouterr().out

    def test_recupera_transacao_da_lixeira(self, capsys, responder, transacoes):
        lixeira = [Transacao("03/03/2024", 300, "Entrada", "Deletada")]
        responder("3")

        DeletarTransacao().recuperar(transacoes, lixeira)

        saida = capsys.readouterr().out
        assert "Transação recuperada com sucesso: 3" in saida
        assert lixeira == []
        assert transacoes[-1].descricao == "Deletada"

    def test_informa_quando_o_id_nao_esta_na_lixeira(self, capsys, responder, transacoes):
        lixeira = [Transacao("03/03/2024", 300, "Entrada", "Deletada")]
        responder("99", "")

        DeletarTransacao().recuperar(transacoes, lixeira)

        assert "Nenhum lixo encontrado com esse numero." in capsys.readouterr().out
        assert len(lixeira) == 1

    def test_repete_a_leitura_quando_o_id_nao_e_inteiro(
        self, capsys, responder, transacoes
    ):
        lixeira = [Transacao("03/03/2024", 300, "Entrada", "Deletada")]
        responder("abc", "3")

        DeletarTransacao().recuperar(transacoes, lixeira)

        saida = capsys.readouterr().out
        assert "ID inválido! Digite um número inteiro." in saida
        assert "Transação recuperada com sucesso: 3" in saida
        assert lixeira == []

    def test_cancela_quando_a_entrada_e_vazia(self, capsys, responder, transacoes):
        lixeira = [Transacao("03/03/2024", 300, "Entrada", "Deletada")]
        responder("")

        DeletarTransacao().recuperar(transacoes, lixeira)

        assert "Operação cancelada." in capsys.readouterr().out
        assert len(lixeira) == 1

    def test_recupera_mantendo_a_ordem_por_id(self, capsys, responder):
        transacoes = [
            Transacao("01/01/2024", 100, "Entrada", "Primeira"),
            Transacao("02/02/2024", 200, "Saida", "Segunda"),
            Transacao("03/03/2024", 300, "Entrada", "Terceira"),
            Transacao("04/04/2024", 400, "Saida", "Quarta"),
        ]
        lixeira = [transacoes.pop(2), transacoes.pop(1)]
        responder("3")

        DeletarTransacao().recuperar(transacoes, lixeira)

        assert "Transação recuperada com sucesso: 3" in capsys.readouterr().out
        assert [t.id for t in transacoes] == [1, 3, 4]
        assert [t.id for t in lixeira] == [2]
