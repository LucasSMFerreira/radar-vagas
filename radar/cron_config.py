from rq import cron

from radar.tarefas import coletar_fonte

# Remotive: no máximo 4 consultas por dia. Aqui são 2.
cron.register(coletar_fonte, queue_name="coleta", args=("remotive",), cron="0 8,18 * * *")

# Adzuna: 3 vezes por dia.
cron.register(coletar_fonte, queue_name="coleta", args=("adzuna",), cron="___")