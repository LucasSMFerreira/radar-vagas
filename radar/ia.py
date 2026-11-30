import httpx

from radar.config import OLLAMA_URL

MODELO = "nomic-embed-text"


def gerar_embeddings(textos: list[str]) -> list[list[float]]:
    """Um embedding (768 números) para cada texto."""
    resposta = httpx.post(
        f"{OLLAMA_URL}/api/embed", json={"model": MODELO, "input": textos}, timeout=300
    )
    resposta.raise_for_status()
    return resposta.json()["embeddings"]


def para_vetor(embedding: list[float]) -> str:
    """Formato de texto que o pgvector entende: [0.1,0.2,...]"""
    return "[" + ",".join(str(n) for n in embedding) + "]"


def texto_da_vaga(titulo: str, descricao: str) -> str:
    return f"search_document: {titulo}\n{descricao[:1500]}"


def texto_do_perfil(perfil: str) -> str:
    return f"search_query: {perfil}"
