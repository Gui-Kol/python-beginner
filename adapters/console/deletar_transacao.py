from adapters.console.formatacao import imprimir_transacao


class DeletarTransacao:
    def deletar(self, transacoes):
        if not transacoes:
            print("Nenhuma transação cadastrada.")
            return
        print("\nTransações cadastradas:")
        for transacao in transacoes:
            imprimir_transacao(transacao)

        try:
            id_transacao = int(input("\nDigite o ID da transação: "))
        except ValueError:
            print("ID inválido!")
            return
        for transacao in transacoes:

            if transacao.id == id_transacao:
                print("Transação apagada com sucesso:", transacao.id)
                transacoes.remove(transacao)
                return

        print("ID não encontrado.")