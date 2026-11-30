import html

import httpx

from radar.config import TELEGRAM_CHAT_ID, TELEGRAM_TOKEN

API = "https://api.telegram.org/bot{token}/{metodo}"


def chamar(metodo: str, **dados):
    """Chama um método da API de bots e devolve o campo result."""
    if not TELEGRAM_TOKEN:
        raise RuntimeError("Defina TELEGRAM_TOKEN no .env")
    resposta = httpx.post(API.format(token=TELEGRAM_TOKEN, metodo=metodo), json=dados, timeout=60)
    resposta.raise_for_status()
    return resposta.json()["result"]


def enviar_mensagem(texto: str, chat_id: str = TELEGRAM_CHAT_ID) -> None:
    chamar(
        "sendMessage",
        chat_id=chat_id,
        text=texto,
        parse_mode="HTML",
        link_preview_options={"is_disabled": True},
    )


def formatar_vagas(vagas: list[dict], titulo: str) -> str:
    linhas = [f"<b>{html.escape(titulo)}</b>", ""]
    if not vagas:
        linhas.append("Nenhuma vaga nova por aqui.")
    for i, vaga in enumerate(vagas, start=1):
        linhas.append(
            f'{i}. <a href="{html.escape(vaga["url"])}">{html.escape(vaga["titulo"])}</a>'
        )
        linhas.append(f"   {html.escape(vaga['empresa'])} · {vaga['fonte']} · {vaga['score']:.2f}")
    linhas += ["", "Fontes: Remotive e Jobs by Adzuna"]
    return "\n".join(linhas)
