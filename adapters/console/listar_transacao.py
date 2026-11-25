from adapters.console.formatacao import imprimir_transacao


class ListarTransacao:
    def listar(self, transacoes):

        if not transacoes:
            print("Nenhuma transação cadastrada.")
            return
        for transacao in transacoes:
            imprimir_transacao(transacao)