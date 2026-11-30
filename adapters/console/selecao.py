from adapters.console.textos import ID_INVALIDO, OPERACAO_CANCELADA


def selecionar_transacao(transacoes, prompt, mensagem_nao_encontrado):
    while True:
        entrada = input(prompt).strip()

        if entrada == "":
            print(OPERACAO_CANCELADA)
            return None

        try:
            id_transacao = int(entrada)
        except ValueError:
            print(ID_INVALIDO)
            continue

        for transacao in transacoes:
            if transacao.id == id_transacao:
                return transacao

        print(mensagem_nao_encontrado)
