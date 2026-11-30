from decimal import Decimal

import pytest

from adapters.console.formatacao import formatar_moeda, imprimir_transacao
from domain.transacao_entidade import Transacao


class TestFormatarMoeda:
    @pytest.mark.parametrize(
        ("valor", "esperado"),
        [
            (0, "R$ 0,00"),
            (1, "R$ 1,00"),
            (10.5, "R$ 10,50"),
            (1500.5, "R$ 1.500,50"),
            (1234567.89, "R$ 1.234.567,89"),
            (-1500.25, "R$ -1.500,25"),
            (Decimal("1.005"), "R$ 1,01"),
            (Decimal("2.665"), "R$ 2,67"),
            (Decimal("1234567.89"), "R$ 1.234.567,89"),
        ],
    )
    def test_formata_valores_no_padrao_brasileiro(self, valor, esperado):
        assert formatar_moeda(valor) == esperado


class TestImprimirTransacao:
    def test_imprime_todos_os_campos_da_transacao(self, capsys):
        transacao = Transacao("01/01/2024", 1500.5, "Entrada", "Salário")

        imprimir_transacao(transacao)

        saida = capsys.readouterr().out
        assert "Transacao numero 1" in saida
        assert "Data: 01/01/2024" in saida
        assert "Valor: R$ 1.500,50" in saida
        assert "Tipo: Entrada" in saida
        assert "Descrição: Salário" in saida
