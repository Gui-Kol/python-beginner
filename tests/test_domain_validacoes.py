from decimal import Decimal

import pytest

from domain.validacoes import data_valida, normalizar_tipo, valor_valido


class TestDataValida:
    @pytest.mark.parametrize(
        "data",
        ["01/01/2024", "31/12/2024", "29/02/2024", "15/06/1999", "1/1/2024"],
    )
    def test_aceita_datas_no_formato_dd_mm_aaaa(self, data):
        assert data_valida(data) is True

    @pytest.mark.parametrize(
        "data",
        [
            "31/02/2024",
            "29/02/2023",
            "00/01/2024",
            "01/13/2024",
            "2024-01-01",
            "01/01/24",
            "",
            "  ",
        ],
    )
    def test_rejeita_datas_invalidas(self, data):
        assert data_valida(data) is False

    @pytest.mark.parametrize("data", [None, 123, 1.5, ["01/01/2024"]])
    def test_rejeita_valores_que_nao_sao_texto(self, data):
        assert data_valida(data) is False


class TestValorValido:
    @pytest.mark.parametrize(
        "valor",
        [1, 10, 0.01, 1500.5, 1_000_000, Decimal("0.01"), Decimal("1500.5")],
    )
    def test_aceita_numeros_maiores_que_zero(self, valor):
        assert valor_valido(valor) is True

    @pytest.mark.parametrize(
        "valor",
        [
            0,
            -1,
            -0.01,
            float("inf"),
            float("-inf"),
            float("nan"),
            Decimal("0"),
            Decimal("-1"),
            Decimal("Infinity"),
            Decimal("NaN"),
        ],
    )
    def test_rejeita_numeros_invalidos(self, valor):
        assert valor_valido(valor) is False

    @pytest.mark.parametrize("valor", [True, False, "10", None, [], {}])
    def test_rejeita_valores_que_nao_sao_numeros(self, valor):
        assert valor_valido(valor) is False


class TestNormalizarTipo:
    @pytest.mark.parametrize(
        ("tipo", "esperado"),
        [
            ("entrada", "Entrada"),
            ("ENTRADA", "Entrada"),
            ("  Entrada  ", "Entrada"),
            ("saida", "Saida"),
            ("SAÍDA", "Saida"),
            ("saída", "Saida"),
            ("Saida", "Saida"),
        ],
    )
    def test_normaliza_tipos_validos(self, tipo, esperado):
        assert normalizar_tipo(tipo) == esperado

    @pytest.mark.parametrize(
        "tipo",
        ["receita", "despesa", "", "  ", "entrada/saida", "saidaa"],
    )
    def test_retorna_none_para_tipos_invalidos(self, tipo):
        assert normalizar_tipo(tipo) is None

    @pytest.mark.parametrize("tipo", [None, 1, 1.5, ["entrada"], {}])
    def test_retorna_none_para_valores_que_nao_sao_texto(self, tipo):
        assert normalizar_tipo(tipo) is None
