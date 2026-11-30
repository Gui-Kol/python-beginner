from adapters.console.textos import DATA_INVALIDA, TIPO_INVALIDO
from adapters.console.validacoes import converter_valor
from domain.transacao_entidade import Transacao
from domain.validacoes import data_valida, normalizar_tipo


class AdicionarTransacao:
    def adicionar(self):
        print(texto_inicio)

        while True:
            data = input(texto_data).strip()
            if data_valida(data):
                break
            print(DATA_INVALIDA)

        while True:
            try:
                valor = converter_valor(input(texto_valor))
                break
            except ValueError as erro:
                print(erro)

        while True:
            tipo = normalizar_tipo(input(texto_tipo))
            if tipo is not None:
                break
            print(TIPO_INVALIDO)

        descricao = input(texto_descricao).strip()
        return Transacao.criar_transacao(data, valor, tipo, descricao)


texto_inicio = """
=========================
Adicionando transacao
-------------------------"""

texto_data = """
Qual a data?
formato (dd/mm/aaaa)

Digite aqui: """

texto_valor = """
Qual o valor?
(ex: 1500,50 ou R$ 1.500,50)

Digite aqui: """

texto_tipo = """
Qual o tipo? (Entrada/Saída)

Digite aqui: """

texto_descricao = """
Deixe uma descrição (Opcional)

Digite aqui: """
