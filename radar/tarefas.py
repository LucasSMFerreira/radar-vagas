from datetime import datetime

from redis import Redis
from rq import Queue

from radar import banco
from radar.coletores import COLETORES
from radar.config import REDIS_URL

redis = Redis.from_url(REDIS_URL)
fila_coleta = Queue("coleta", connection=redis)


def coletar_fonte(fonte: str) -> int:
    """Executada pelo worker: coleta uma fonte e salva no banco."""
    vagas = COLETORES[fonte]()
    novas = banco.salvar_vagas(vagas)
    print(f"[{fonte}] {len(vagas)} recebidas, {novas} novas")
    return novas


def pulso() -> str:
    """Tarefa mínima, para testar o agendador sem gastar consultas."""
    agora = datetime.now().isoformat(timespec="seconds")
    print(f"pulso {agora}")
    return agora