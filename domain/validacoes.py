import math
import unicodedata
from datetime import datetime


def data_valida(data):
    if not isinstance(data, str):
        return False

    try:
        datetime.strptime(data, "%d/%m/%Y")
        return True
    except ValueError:
        return False


def valor_valido(valor):
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        return False

    return math.isfinite(valor) and valor > 0


def normalizar_tipo(tipo):
    if not isinstance(tipo, str):
        return None

    tipo = _sem_acentos(tipo.strip().lower())

    if tipo == "entrada":
        return "Entrada"
    if tipo == "saida":
        return "Saida"

    return None


def _sem_acentos(texto):
    return "".join(
        caractere
        for caractere in unicodedata.normalize("NFD", texto)
        if unicodedata.category(caractere) != "Mn"
    )
