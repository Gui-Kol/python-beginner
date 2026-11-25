def formatar_moeda(valor):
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
