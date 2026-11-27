from adapters.console.formatacao import imprimir_transacao


class DeletarTransacao:
    def deletar(self, transacoes, lixeira):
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
                lixeira.append(transacao)
                transacoes.remove(transacao)
                return

        print("ID não encontrado.")

    def recuperar(self,transacoes,lixeira):
        if not lixeira:
            print("\nA lixeira está vazia.")
            return

        print("Lista de itens excluidos: ")
        for lixo in lixeira:
            imprimir_transacao(lixo)
        id = int(input("\nNumero do item que quer recuperar: "))
        for lixo in lixeira:
            if lixo.id == id:
                transacoes.insert(lixo.id - 1, lixo)
                lixeira.remove(lixo)
                print("Transação recuperada com sucesso:", lixo.id)
                return

        print("\nNenhum lixo encontrado com esse numero.")