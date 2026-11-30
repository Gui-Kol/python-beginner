import pytest

from adapters.console.validacoes import converter_valor


class TestConverterValor:
    @pytest.mark.parametrize(
        ("texto", "esperado"),
        [
            ("100", 100.0),
            ("0,01", 0.01),
            ("1500.50", 1500.5),
            ("1.500,50", 1500.5),
            ("R$ 1.500,50", 1500.5),
            ("r$ 1.500,50", 1500.5),
            ("R$1500,50", 1500.5),
            ("1.500", 1500.0),
            ("1.000.000", 1_000_000.0),
            ("1.234.567,89", 1_234_567.89),
            ("  250,75  ", 250.75),
        ],
    )
    def test_converte_formatos_aceitos(self, texto, esperado):
        assert converter_valor(texto) == pytest.approx(esperado)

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
