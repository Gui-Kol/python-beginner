from adapters.console.formatacao import formatar_moeda
from adapters.console.validacoes import converter_valor
from domain.validacoes import data_valida, normalizar_tipo


class AtualizarTransacao:

    def atualizar(self, transacoes):
        if not transacoes:
            print("Nenhuma transação cadastrada.")
            return

        print("\nTransações cadastradas:")
        for transacao in transacoes:
            print(f"ID: {transacao.id} | {transacao.descricao} | {transacao.valor} | {transacao.tipo}")

        transacao = self._selecionar_transacao(transacoes)
        if transacao is None:
            return

        print("Data atual:", transacao.data)
        data = self._ler_data(transacao.data)

        print("Valor atual:", formatar_moeda(transacao.valor))
        valor = self._ler_valor(transacao.valor)

        print("Tipo atual:", transacao.tipo)
        tipo = self._ler_tipo(transacao.tipo)

        print("Descrição atual:", transacao.descricao)
        descricao = self._ler_descricao(transacao.descricao)

        transacao.atualizar(data, valor, tipo, descricao)

        print("Transação atualizada com sucesso!")

    @staticmethod
    def _selecionar_transacao(transacoes):
        while True:
            entrada = input(
                "\nDigite o ID da transação (Enter para cancelar): "
            ).strip()

            if entrada == "":
                print("Operação cancelada.")
                return None

            try:
                id_transacao = int(entrada)
            except ValueError:
                print("ID inválido! Digite um número inteiro.")
                continue

            for transacao in transacoes:
                if transacao.id == id_transacao:
                    return transacao

            print("ID não encontrado! Tente novamente.")

    @staticmethod
    def _ler_data(data_atual):
        while True:
            data = input("Nova data (dd/mm/aaaa): ").strip()

            if data == "":
                return data_atual

            if data_valida(data):
                return data

            print("Data inválida! Use o formato dd/mm/aaaa.")

    @staticmethod
    def _ler_valor(valor_atual):
        while True:
            texto = input("Novo valor: ").strip()

            if texto == "":
                return valor_atual

            try:
                return converter_valor(texto)
            except ValueError as erro:
                print(erro)

    @staticmethod
    def _ler_tipo(tipo_atual):
        while True:
            texto = input("Novo tipo (Entrada/Saída): ").strip()

            if texto == "":
                return tipo_atual

            tipo = normalizar_tipo(texto)

            if tipo is not None:
                return tipo

            print("Tipo inválido! Digite apenas Entrada ou Saída.")

    @staticmethod
    def _ler_descricao(descricao_atual):
        descricao = input("Nova descrição: ").strip()
        return descricao if descricao != "" else descricao_atual
