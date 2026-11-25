from adapters.console.controle_transacoes import Controle

controle = Controle()
class Opcoes:
    def escolha(self):
        while True:
            try:
                escolha = int(input(menu_opcoes))
            except ValueError:
                print("\nPor favor digite um numero inteiro!")
                continue
            if escolha == 0:
                print("Saindo do sistema...")
                break
            if escolha < 1 or escolha > 4:
                print("\nEscolha inválida! Digite um número entre 0 e 4.")
                continue
            controle.controle(escolha)


menu_opcoes = """
=========================
    MENU DE OPÇÕES
=========================

1. Adicionar transação
2. Listar transações
3. Atualizar transação
4. Deletar transação
0. Sair

Digite o numero desejado: """