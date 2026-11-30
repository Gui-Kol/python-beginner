from decimal import ROUND_HALF_UP, Decimal


def formatar_moeda(valor):
    valor = Decimal(str(valor)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    texto = f"{valor:,.2f}"
    texto = texto.replace(",", "X").replace(".", ",").replace("X", ".")
    return f"R$ {texto}"


def imprimir_transacao(transacao):
    print(
        f"\nTransacao numero {transacao.id}\n"
        f"Data: {transacao.data}\n"
        f"Valor: {formatar_moeda(transacao.valor)}\n"
        f"Tipo: {transacao.tipo}\n"
        f"Descrição: {transacao.descricao}\n"
    )
