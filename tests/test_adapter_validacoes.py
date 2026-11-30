from decimal import Decimal

import pytest

from adapters.console.validacoes import converter_valor


class TestConverterValor:
    @pytest.mark.parametrize(
        ("texto", "esperado"),
        [
            ("100", Decimal("100")),
            ("0,01", Decimal("0.01")),
            ("1500.50", Decimal("1500.50")),
            ("1.500,50", Decimal("1500.50")),
            ("R$ 1.500,50", Decimal("1500.50")),
            ("r$ 1.500,50", Decimal("1500.50")),
            ("R$1500,50", Decimal("1500.50")),
            ("1.500", Decimal("1500")),
            ("1.000.000", Decimal("1000000")),
            ("1.234.567,89", Decimal("1234567.89")),
            ("  250,75  ", Decimal("250.75")),
        ],
    )
    def test_converte_formatos_aceitos(self, texto, esperado):
        assert converter_valor(texto) == esperado

    def test_retorna_decimal(self):
        assert isinstance(converter_valor("10,50"), Decimal)

    @pytest.mark.parametrize("texto", ["", "   ", "R$", "r$ "])
    def test_converte_texto_vazio_em_erro(self, texto):
        with pytest.raises(ValueError, match="Digite um número"):
            converter_valor(texto)

    @pytest.mark.parametrize("texto", ["abc", "1,2,3", "10..5", "--10"])
    def test_levanta_erro_para_texto_nao_numerico(self, texto):
        with pytest.raises(ValueError, match="Digite apenas números"):
            converter_valor(texto)

    @pytest.mark.parametrize("texto", ["0", "0,00", "-5", "-1.500,00", "0.0"])
    def test_levanta_erro_para_valores_menores_ou_iguais_a_zero(self, texto):
        with pytest.raises(ValueError, match="maior que zero"):
            converter_valor(texto)
