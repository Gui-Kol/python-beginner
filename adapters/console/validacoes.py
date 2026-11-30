import re
from decimal import Decimal, InvalidOperation

from domain.validacoes import valor_valido


def converter_valor(texto):
    texto = texto.upper().replace("R$", "").replace(" ", "")

    if not texto:
        raise ValueError("Valor inválido! Digite um número.")

    if "," in texto:
        texto = texto.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"\d{1,3}(\.\d{3})+", texto):
        texto = texto.replace(".", "")

    try:
        valor = Decimal(texto)
    except InvalidOperation:
        raise ValueError("Valor inválido! Digite apenas números.") from None

    if not valor_valido(valor):
        raise ValueError("Valor inválido! O valor deve ser maior que zero.")

    return valor
