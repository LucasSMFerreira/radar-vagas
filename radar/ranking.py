import re

from sqlalchemy import text

from radar.banco import engine

# Título precisa ser da área: desenvolvimento, dados, automação ou IA.
INCLUIR = (
    r"(^|\W)(desenvolvedor|desenvolvedora|developer|dev|programador|programadora|"
    r"engenheir[oa] de software|software engineer|back-?end|full-?stack|python|java|"
    r"django|fastapi|flask|spring|api|dados|data|automação|automacao|automation|rpa|"
    r"integração|integracao|devops|ia|ai|machine learning|llm|ti)(\W|$)"
)

# Nível acima de júnior ou cargo fora da área.
EXCLUIR = (
    r"(^|\W)(senior|sênior|sr|pleno|pl|lead|líder|lider|staff|principal|head|"
    r"gerente|coordenador|coordenadora|manager|especialista|arquiteto|arquiteta|"
    r"professor|professora|instrutor|instrutora|tutor|vendedor|vendedora|comercial)(\W|$)"
)

# Bônus: vagas de entrada e vagas que dá para fazer morando em Búzios.
PALAVRAS_BONUS = {"júnior", "junior", "jr", "estágio", "estagio", "estagiário", "trainee", "intern"}
BONUS = 0.05
LOCAL_BOM = (
    r"(remot|home office|rio de janeiro|búzios|buzios|cabo frio|macaé|macae|niterói|niteroi)"
)
BONUS_LOCAL = 0.03

SQL_TOP = text("""
    SELECT v.id, v.titulo, v.empresa, v.local, v.url, v.fonte,
           1 - (v.embedding <=> p.embedding) AS score,
           (coalesce(v.local, '') || ' ' || v.titulo) ~* :local_bom AS local_bom
    FROM vagas v CROSS JOIN perfil p
    WHERE v.embedding IS NOT NULL
      AND v.coletada_em > now() - (:dias * interval '1 day')
      AND v.titulo ~* :incluir
      AND NOT (v.titulo ~* :excluir)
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


def titulo_relevante(titulo: str) -> bool:
    """Mesma regra do SQL, em Python, para os testes."""
    return bool(re.search(INCLUIR, titulo, re.IGNORECASE)) and not re.search(
        EXCLUIR, titulo, re.IGNORECASE
    )


def top_vagas(
    limite: int = 10, dias: int = 7, busca: str = "", so_novas: bool = False
) -> list[dict]:
    parametros = {
        "limite": limite * 3,
        "dias": dias,
        "busca": busca,
        "incluir": INCLUIR,
        "excluir": EXCLUIR,
        "local_bom": LOCAL_BOM,
        "so_novas": so_novas,
    }
    with engine.connect() as conn:
        linhas = conn.execute(SQL_TOP, parametros).mappings().all()
    vagas = []
    for linha in linhas:
        vaga = dict(linha)
        vaga["score"] += bonus(vaga["titulo"]) + (BONUS_LOCAL if vaga.pop("local_bom") else 0.0)
        vagas.append(vaga)
    vagas.sort(key=lambda v: v["score"], reverse=True)
    return vagas[:limite]
