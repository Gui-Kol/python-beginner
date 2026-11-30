from adapters.console.formatacao import imprimir_transacao
from adapters.console.selecao import selecionar_transacao


class DeletarTransacao:
    def deletar(self, transacoes, lixeira):
        if not transacoes:
            print("Nenhuma transação cadastrada.")
            return
        print("\nTransações cadastradas:")
        for transacao in transacoes:
            imprimir_transacao(transacao)

        transacao = selecionar_transacao(
            transacoes,
            "\nDigite o ID da transação (Enter para cancelar): ",
            "ID não encontrado.",
        )
        if transacao is None:
            return

        print("Transação apagada com sucesso:", transacao.id)
        lixeira.append(transacao)
        transacoes.remove(transacao)

    def recuperar(self, transacoes, lixeira):
        if not lixeira:
            print("\nA lixeira está vazia.")
            return

        print("Lista de itens excluidos: ")
        for lixo in lixeira:
            imprimir_transacao(lixo)

        lixo = selecionar_transacao(
            lixeira,
            "\nNumero do item que quer recuperar (Enter para cancelar): ",
            "\nNenhum lixo encontrado com esse numero.",
        )
        if lixo is None:
            return

        transacoes.append(lixo)
        transacoes.sort(key=lambda transacao: transacao.id)
        lixeira.remove(lixo)
        print("Transação recuperada com sucesso:", lixo.id)