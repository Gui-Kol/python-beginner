from decimal import Decimal
from types import SimpleNamespace

from adapters.console.calcular_saldo import CalcularSaldo
from domain.transacao_entidade import Transacao


class TestCalcularSaldo:
    def test_informa_quando_nao_ha_transacoes(self, capsys):
        CalcularSaldo().calcular([])

        assert "Sem nenhuma transação salva!" in capsys.readouterr().out

    def test_calcula_saldo_e_quantidade_de_transacoes(self, capsys):
        transacoes = [
            Transacao("01/01/2024", 1000, "Entrada", "Salário"),
            Transacao("02/01/2024", 250.5, "Saida", "Aluguel"),
            Transacao("03/01/2024", 49.5, "Entrada", "Freela"),
        ]

        CalcularSaldo().calcular(transacoes)

        saida = capsys.readouterr().out
        assert "Saldo: R$ 799,00" in saida
        assert "Quantidade de transações: 3" in saida

    def test_soma_valores_decimais_sem_perda(self, capsys):
        transacoes = [
            Transacao("01/01/2024", Decimal("0.10"), "Entrada", "A"),
            Transacao("02/01/2024", Decimal("0.20"), "Entrada", "B"),
        ]

        CalcularSaldo().calcular(transacoes)

        assert "Saldo: R$ 0,30" in capsys.readouterr().out

    def test_saldo_negativo_e_formatado_corretamente(self, capsys):
        transacoes = [
            Transacao("01/01/2024", 100, "Entrada", "Entrada"),
            Transacao("02/01/2024", 350.25, "Saida", "Saída"),
        ]

        CalcularSaldo().calcular(transacoes)

        assert "Saldo: R$ -250,25" in capsys.readouterr().out

    def test_ignora_tipos_desconhecidos_no_saldo_mas_conta_a_transacao(self, capsys):
        transacoes = [
            SimpleNamespace(tipo="Entrada", valor=100),
            SimpleNamespace(tipo="Outro", valor=999),
        ]

        CalcularSaldo().calcular(transacoes)

        saida = capsys.readouterr().out
        assert "Saldo: R$ 100,00" in saida
        assert "Quantidade de transações: 2" in saida
