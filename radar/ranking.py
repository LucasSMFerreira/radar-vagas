import re

from sqlalchemy import text

from radar.banco import engine

EXCLUIR = ["%senior%", "%sênior%", "%sr.%", "%lead%", "%staff%", "%principal%", "%especialista%"]
PALAVRAS_BONUS = {"júnior", "junior", "jr", "estágio", "estagio", "trainee", "intern"}
BONUS = 0.05

SQL_TOP = text("""
    SELECT v.id, v.titulo, v.empresa, v.local, v.url, v.fonte,
           1 - (v.embedding <=> p.embedding) AS score
    FROM vagas v CROSS JOIN perfil p
    WHERE v.embedding IS NOT NULL
      AND v.coletada_em > now() - (:dias * interval '1 day')
      AND NOT (v.titulo ILIKE ANY (:excluir))
      AND (CAST(:busca AS TEXT) = ''
           OR v.titulo ILIKE '%' || CAST(:busca AS TEXT) || '%'
           OR v.descricao ILIKE '%' || CAST(:busca AS TEXT) || '%')
      AND (NOT CAST(:so_novas AS BOOLEAN) OR v.enviada_em IS NULL)
    ORDER BY score DESC
    LIMIT :limite
""")


def bonus(titulo: str) -> float:
    """Bônus para vagas de entrada, comparando palavras inteiras."""
    palavras = set(re.findall(r"\w+", titulo.lower()))
    return BONUS if palavras & PALAVRAS_BONUS else 0.0


def top_vagas(
    limite: int = 10, dias: int = 7, busca: str = "", so_novas: bool = False
) -> list[dict]:
    parametros = {
        "limite": limite * 3,
        "dias": dias,
        "busca": busca,
        "excluir": EXCLUIR,
        "so_novas": so_novas,
    }
    with engine.connect() as conn:
        linhas = conn.execute(SQL_TOP, parametros).mappings().all()
    vagas = [dict(linha) | {"score": linha["score"] + bonus(linha["titulo"])} for linha in linhas]
    vagas.sort(key=lambda v: v["score"], reverse=True)
    return vagas[:limite]
