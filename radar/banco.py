from sqlalchemy import create_engine, text

from radar import ia
from radar.config import DATABASE_URL
from radar.modelos import Vaga

engine = create_engine(DATABASE_URL, pool_pre_ping=True)

SQL_INSERIR = text("""
    INSERT INTO vagas (fonte, id_externo, titulo, empresa, local, url, descricao, publicada_em)
    VALUES (:fonte, :id_externo, :titulo, :empresa, :local, :url, :descricao, :publicada_em)
    ON CONFLICT (fonte, id_externo) DO NOTHING
    RETURNING id
""")


def salvar_vagas(vagas: list[Vaga]) -> int:
    """Grava as vagas e devolve quantas eram novas."""
    novas = 0
    with engine.begin() as conn:
        for vaga in vagas:
            if conn.execute(SQL_INSERIR, vaga.model_dump()).first() is not None:
                novas += 1
    return novas


def vagas_sem_embedding(limite: int):
    with engine.connect() as conn:
        return conn.execute(
            text(
                "SELECT id, titulo, descricao FROM vagas WHERE embedding IS NULL ORDER BY id LIMIT :limite"
            ),
            {"limite": limite},
        ).all()


def salvar_embeddings(pares: list[tuple[int, list[float]]]) -> None:
    with engine.begin() as conn:
        for id_vaga, vetor in pares:
            conn.execute(
                text("UPDATE vagas SET embedding = CAST(:vetor AS vector) WHERE id = :id"),
                {"vetor": ia.para_vetor(vetor), "id": id_vaga},
            )


def salvar_perfil(texto_perfil: str, vetor: list[float]) -> None:
    with engine.begin() as conn:
        conn.execute(
            text("""
                INSERT INTO perfil (id, texto, embedding)
                VALUES (1, :texto, CAST(:vetor AS vector))
                ON CONFLICT (id) DO UPDATE
                SET texto = EXCLUDED.texto, embedding = EXCLUDED.embedding, atualizado_em = now()
            """),
            {"texto": texto_perfil, "vetor": ia.para_vetor(vetor)},
        )


def marcar_enviadas(ids: list[int]) -> None:
    with engine.begin() as conn:
        conn.execute(text("UPDATE vagas SET enviada_em = now() WHERE id = ANY(:ids)"), {"ids": ids})
