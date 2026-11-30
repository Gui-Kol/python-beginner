import pytest

from domain.transacao_entidade import Transacao


@pytest.fixture(autouse=True)
def resetar_contador_de_transacoes():
    """Garante que cada teste comece com o contador de IDs zerado."""
    Transacao.ultimo_id = 0
    yield
    Transacao.ultimo_id = 0
