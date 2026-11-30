import httpx
import respx

from radar import ia
from radar.ranking import BONUS, bonus


def test_bonus_palavra_inteira():
    assert bonus("Desenvolvedor Python Júnior") == BONUS
    assert bonus("Estágio em Back-end") == BONUS
    assert bonus("Python Developer") == 0.0


def test_para_vetor():
    assert ia.para_vetor([0.5, -1.0]) == "[0.5,-1.0]"


@respx.mock
def test_gerar_embeddings():
    respx.post(f"{ia.OLLAMA_URL}/api/embed").mock(
        return_value=httpx.Response(200, json={"embeddings": [[0.1, 0.2]]})
    )
    assert ia.gerar_embeddings(["oi"]) == [[0.1, 0.2]]
