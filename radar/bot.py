import time

import httpx

from radar import telegram
from radar.config import TELEGRAM_CHAT_ID
from radar.ranking import top_vagas

AJUDA = (
    "Comandos:\n"
    "/top - as 10 vagas mais compatíveis da semana\n"
    "/buscar termo - filtra por uma palavra\n"
    "/ajuda - esta mensagem"
)


def responder(texto: str) -> str:
    comando, _, resto = texto.strip().partition(" ")
    comando = comando.split("@")[0].lower()
    termo = resto.strip()
    if comando == "/top":
        return telegram.formatar_vagas(top_vagas(), "Top 10 da semana")
    if comando == "/buscar":
        if not termo:
            return "Use assim: /buscar fastapi"
        return telegram.formatar_vagas(top_vagas(busca=termo), f"Busca: {termo}")
    return AJUDA


def main() -> None:
    offset = 0
    print("Bot ouvindo...")
    while True:
        try:
            atualizacoes = telegram.chamar("getUpdates", offset=offset, timeout=50)
        except httpx.HTTPError as erro:
            print(f"Erro ao buscar mensagens: {erro}")
            time.sleep(10)
            continue
        for atualizacao in atualizacoes:
            offset = atualizacao["update_id"] + 1
            mensagem = atualizacao.get("message") or {}
            chat_id = str(mensagem.get("chat", {}).get("id", ""))
            if chat_id != TELEGRAM_CHAT_ID:
                continue
            try:
                resposta = responder(mensagem.get("text", ""))
            except Exception as erro:
                resposta = f"Deu erro: {erro}"
            telegram.enviar_mensagem(resposta, chat_id)


if __name__ == "__main__":
    main()
