from domain.validacoes import data_valida, normalizar_tipo, para_decimal, valor_valido


class Transacao:
    ultimo_id = 0

    def __init__(self, data, valor, tipo, descricao):
        tipo, valor = self._validar_dados(data, valor, tipo)
        Transacao.ultimo_id += 1
        self.id = Transacao.ultimo_id
        self.data = data
        self.valor = valor
        self.tipo = tipo
        self.descricao = descricao

    @staticmethod
    def _validar_dados(data, valor, tipo):
        tipo_normalizado = normalizar_tipo(tipo)

        if not data_valida(data):
            raise ValueError("Data inválida. Use o formato dd/mm/aaaa.")

        if not valor_valido(valor):
            raise ValueError("O valor deve ser um número maior que zero.")

        if tipo_normalizado is None:
            raise ValueError("Tipo inválido. Use Entrada ou Saida.")

        return tipo_normalizado, para_decimal(valor)

    @staticmethod
    def criar_transacao(data, valor, tipo, descricao):
        return Transacao(data, valor, tipo, descricao)

    def atualizar(self, data, valor, tipo, descricao):
        tipo, valor = self._validar_dados(data, valor, tipo)
        self.data = data
        self.valor = valor
        self.tipo = tipo
        self.descricao = descricao
