from adapters.console.listar_transacao import ListarTransacao
from domain.transacao_entidade import Transacao


class TestListarTransacao:
    def test_informa_quando_nao_ha_transacoes(self, capsys):
        ListarTransacao().listar([])

        assert "Nenhuma transação cadastrada." in capsys.readouterr().out

    def test_lista_todas_as_transacoes(self, capsys):
        transacoes = [
            Transacao("01/01/2024", 100, "Entrada", "Primeira"),
            Transacao("02/02/2024", 200, "Saida", "Segunda"),
        ]

        ListarTransacao().listar(transacoes)

        saida = capsys.readouterr().out
        assert "Transacao numero 1" in saida
        assert "Descrição: Primeira" in saida
        assert "Transacao numero 2" in saida
        assert "Descrição: Segunda" in saida
