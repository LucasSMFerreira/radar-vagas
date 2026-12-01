from datetime import datetime

import httpx
from redis import Redis
from rq import Queue

from radar import banco, ia
from radar.coletores import COLETORES
from radar.config import REDIS_URL, UPTIME_KUMA_PUSH_URL

redis = Redis.from_url(REDIS_URL)
fila_coleta = Queue("coleta", connection=redis)
fila_ia = Queue("ia", connection=redis)
fila_avisos = Queue("avisos", connection=redis)


def enviar_resumo() -> int:
    """Manda as melhores vagas inéditas e marca como enviadas."""
    from radar import telegram
    from radar.ranking import top_vagas

    vagas = top_vagas(so_novas=True)
    telegram.enviar_mensagem(telegram.formatar_vagas(vagas, "Radar de Vagas: suas 10 de hoje"))
    banco.marcar_enviadas([v["id"] for v in vagas])
    return len(vagas)


def coletar_fonte(fonte: str) -> int:
    """Executada pelo worker: coleta uma fonte e salva no banco."""
    vagas = COLETORES[fonte]()
    novas = banco.salvar_vagas(vagas)
    avisar_monitor()
    print(f"[{fonte}] {len(vagas)} recebidas, {novas} novas")
    if novas:
        fila_ia.enqueue(gerar_embeddings_pendentes, job_timeout=3600)
    return novas


def avisar_monitor() -> None:
    """Avisa o Uptime Kuma que a coleta rodou. Nunca derruba a tarefa."""
    if not UPTIME_KUMA_PUSH_URL:
        return
    try:
        httpx.get(UPTIME_KUMA_PUSH_URL, timeout=10)
    except httpx.HTTPError as erro:
        print(f"Monitor fora do ar: {erro}")


def pulso() -> str:
    """Tarefa mínima, para testar o agendador sem gastar consultas."""
    agora = datetime.now().isoformat(timespec="seconds")
    print(f"pulso {agora}")
    return agora


def gerar_embeddings_pendentes(lote: int = 16) -> int:
    """Gera embeddings para todas as vagas que ainda não têm."""
    total = 0
    while vagas := banco.vagas_sem_embedding(lote):
        textos = [ia.texto_da_vaga(v.titulo, v.descricao) for v in vagas]
        vetores = ia.gerar_embeddings(textos)
        banco.salvar_embeddings([(v.id, vetor) for v, vetor in zip(vagas, vetores, strict=True)])
        total += len(vagas)
    print(f"[ia] {total} embeddings gerados")
    return total
