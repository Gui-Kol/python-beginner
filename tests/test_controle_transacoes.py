from types import SimpleNamespace

import adapters.console.controle_transacoes as controle_module
from adapters.console.controle_transacoes import Controle


def instalar_fake(monkeypatch, nome, metodo, registro, retorno=None, nome_registro=None):
    def fake(*args):
        registro.append((nome_registro or nome, args))
        return retorno

    monkeypatch.setattr(controle_module, nome, SimpleNamespace(**{metodo: fake}))


class TestControle:
    def test_opcao_1_adiciona_transacao_na_lista(self, monkeypatch):
        monkeypatch.setattr(controle_module, "transacoes", [])
        instalar_fake(
            monkeypatch, "adicionar_transacao", "adicionar", [], retorno="nova-transacao"
        )

        Controle().controle(1)

        assert controle_module.transacoes == ["nova-transacao"]

    def test_opcao_2_lista_as_transacoes(self, monkeypatch):
        transacoes = ["a", "b"]
        monkeypatch.setattr(controle_module, "transacoes", transacoes)
        registro = []
        instalar_fake(monkeypatch, "listar_transacao", "listar", registro)

        Controle().controle(2)

        assert registro == [("listar_transacao", (transacoes,))]

    def test_opcao_3_atualiza_as_transacoes(self, monkeypatch):
        transacoes = ["a"]
        monkeypatch.setattr(controle_module, "transacoes", transacoes)
        registro = []
        instalar_fake(monkeypatch, "atualizar_transacao", "atualizar", registro)

        Controle().controle(3)

        assert registro == [("atualizar_transacao", (transacoes,))]

    def test_opcao_4_move_para_a_lixeira(self, monkeypatch):
        transacoes = ["a"]
        lixeira = []
        monkeypatch.setattr(controle_module, "transacoes", transacoes)
        monkeypatch.setattr(controle_module, "lixeira", lixeira)
        registro = []
        instalar_fake(monkeypatch, "deletar_transacao", "deletar", registro)

        Controle().controle(4)

        assert registro == [("deletar_transacao", (transacoes, lixeira))]

    def test_opcao_5_calcula_o_saldo(self, monkeypatch):
        transacoes = ["a", "b"]
        monkeypatch.setattr(controle_module, "transacoes", transacoes)
        registro = []
        instalar_fake(monkeypatch, "calcular_saldo", "calcular", registro)

        Controle().controle(5)

        assert registro == [("calcular_saldo", (transacoes,))]

    def test_opcao_6_recupera_da_lixeira(self, monkeypatch):
        transacoes = []
        lixeira = ["x"]
        monkeypatch.setattr(controle_module, "transacoes", transacoes)
        monkeypatch.setattr(controle_module, "lixeira", lixeira)
        registro = []
        instalar_fake(
            monkeypatch,
            "deletar_transacao",
            "recuperar",
            registro,
            nome_registro="recuperar",
        )

        Controle().controle(6)

        assert registro == [("recuperar", (transacoes, lixeira))]

    def test_imprime_a_opcao_escolhida(self, capsys, monkeypatch):
        monkeypatch.setattr(controle_module, "listar_transacao", SimpleNamespace(listar=lambda _: None))

        Controle().controle(2)

        assert "Você escolheu a opção: (2)" in capsys.readouterr().out

    def test_opcao_desconhecida_nao_executa_nada(self, monkeypatch):
        def falhar(*args):
            raise AssertionError("nenhum comando deveria ser executado")

        for nome, metodo in [
            ("adicionar_transacao", "adicionar"),
            ("listar_transacao", "listar"),
            ("atualizar_transacao", "atualizar"),
            ("deletar_transacao", "deletar"),
            ("calcular_saldo", "calcular"),
        ]:
            monkeypatch.setattr(controle_module, nome, SimpleNamespace(**{metodo: falhar}))

        Controle().controle(99)
