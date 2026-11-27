from adapters.console.calcular_saldo import CalcularSaldo
from adapters.console.deletar_transacao import DeletarTransacao
from adapters.console.adicionar_transacao import AdicionarTransacao
from adapters.console.atualizar_transacao import AtualizarTransacao
from adapters.console.listar_transacao import ListarTransacao

transacoes = list()
lixeira = list()
adicionar_transacao = AdicionarTransacao()
listar_transacao = ListarTransacao()
atualizar_transacao = AtualizarTransacao()
deletar_transacao = DeletarTransacao()
calcular_saldo = CalcularSaldo()

class Controle:

    def controle(self, escolha):
        print("\nVocê escolheu a opção: ({})".format(escolha))
        match escolha:
            case 1:
                transacoes.append(adicionar_transacao.adicionar())
            case 2:
                listar_transacao.listar(transacoes)
            case 3:
                atualizar_transacao.atualizar(transacoes)
            case 4:
                deletar_transacao.deletar(transacoes, lixeira)
            case 5:
                calcular_saldo.calcular(transacoes)
            case 6:
                deletar_transacao.recuperar(transacoes, lixeira)