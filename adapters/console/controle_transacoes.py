from adapters.console.deletar_transacao import DeletarTransacao
from adapters.console.adicionar_transacao import AdicionarTransacao
from adapters.console.atualizar_transacao import AtualizarTransacao
from adapters.console.listar_transacao import ListarTransacao

transacoes = list()
adicionar_transacao = AdicionarTransacao()
listar_transacao = ListarTransacao()
atualizar_transacao = AtualizarTransacao()
deletar_transacao = DeletarTransacao()
class Controle:

    def controle(self, escolha):
        print("Você escolheu a opção: ({})".format(escolha))
        if escolha < 1 or escolha > 4:
            print("Escolha invalida!")
            return
        match escolha:
            case 1:
                transacoes.append(adicionar_transacao.adicionar())
            case 2:
                listar_transacao.listar(transacoes)
            case 3:
                atualizar_transacao.atualizar(transacoes)
            case 4:
                deletar_transacao.deletar(transacoes)