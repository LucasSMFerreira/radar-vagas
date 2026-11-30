from rq import cron

from radar.tarefas import coletar_fonte, enviar_resumo

# Remotive: no máximo 4 consultas por dia. Aqui são 2.
cron.register(coletar_fonte, queue_name="coleta", args=("remotive",), cron="0 8,18 * * *")

# Adzuna: 3 vezes por dia.
cron.register(coletar_fonte, queue_name="coleta", args=("adzuna",), cron="30 8,13,18 * * *")

# Resumo diário no Telegram, depois da coleta das 8h e das 8h30.
cron.register(enviar_resumo, queue_name="avisos", cron="0 9 * * *")
