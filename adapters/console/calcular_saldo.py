from decimal import Decimal

from adapters.console import formatacao


class CalcularSaldo:
    def calcular(self, transacoes):
        if not transacoes:
            print("Sem nenhuma transação salva!")
            return
        saldo = Decimal("0")
        transacoes_total = 0
        for transacao in transacoes:
            entrada = "Entrada"
            saida = "Saida"
            tipo = transacao.tipo
            valor = transacao.valor
            if tipo == entrada:
                saldo += valor
            elif tipo == saida:
                saldo -= valor
            transacoes_total += 1
        print(f"Saldo: {formatacao.formatar_moeda(saldo)}\nQuantidade de transações: {transacoes_total}")
