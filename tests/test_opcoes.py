import pytest

import adapters.console.opcoes as opcoes_module
from adapters.console.opcoes import Opcoes


@pytest.fixture
def responder(monkeypatch):
    def _responder(*respostas):
        respostas = iter(respostas)
        monkeypatch.setattr("builtins.input", lambda *_: next(respostas))

    return _responder


@pytest.fixture
def controle_falso(monkeypatch):
    chamadas = []
    monkeypatch.setattr(
        opcoes_module.controle, "controle", lambda escolha: chamadas.append(escolha)
    )
    return chamadas


class TestEscolha:
    def test_encaminha_opcao_valida_para_o_controle(self, capsys, responder, controle_falso):
        responder("1", "0")

        Opcoes().escolha()

        assert controle_falso == [1]
        assert "Saindo do sistema..." in capsys.readouterr().out

    @pytest.mark.parametrize("escolha", [1, 2, 3, 4, 5, 6])
    def test_aceita_todas_as_opcoes_do_menu(self, responder, controle_falso, escolha):
        responder(str(escolha), "0")

        Opcoes().escolha()

        assert controle_falso == [escolha]

    def test_repete_quando_a_entrada_nao_e_inteira(self, capsys, responder, controle_falso):
        responder("abc", "0")

        Opcoes().escolha()

        assert "Por favor digite um numero inteiro!" in capsys.readouterr().out
        assert controle_falso == []

    @pytest.mark.parametrize("escolha", ["7", "-1", "99"])
    def test_repete_quando_a_opcao_esta_fora_do_intervalo(
        self, capsys, responder, controle_falso, escolha
    ):
        responder(escolha, "0")

        Opcoes().escolha()

        saida = capsys.readouterr().out
        assert f"Escolha inválida ({escolha})!" in saida
        assert "Digite um número entre 0 e 6." in saida
        assert controle_falso == []

    def test_sai_sem_chamar_o_controle_com_zero(self, capsys, responder, controle_falso):
        responder("0")

        Opcoes().escolha()

        assert "Saindo do sistema..." in capsys.readouterr().out
        assert controle_falso == []
