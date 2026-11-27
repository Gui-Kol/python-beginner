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
            if escolha < 0 or escolha > 6:
                print(f"\nEscolha inválida ({escolha})! Digite um número entre 0 e 5.")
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
5. Ver saldo atual
6. Recuperar transação deletada
0. Sair

Digite o numero desejado: """