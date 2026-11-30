import httpx
import respx

from radar import bot, telegram

VAGA = {
    "id": 1,
    "titulo": "C++ & <Rust>",
    "empresa": "ACME",
    "url": "https://x",
    "fonte": "adzuna",
    "score": 0.71,
}


def test_formatar_escapa_html():
    texto = telegram.formatar_vagas([VAGA], "Teste")
    assert "C++ &amp; &lt;Rust&gt;" in texto
    assert "0.71" in texto


def test_formatar_lista_vazia():
    assert "Nenhuma vaga nova" in telegram.formatar_vagas([], "Teste")


@respx.mock
def test_enviar_mensagem(monkeypatch):
    monkeypatch.setattr(telegram, "TELEGRAM_TOKEN", "token-falso")
    rota = respx.post(url__startswith="https://api.telegram.org/bottoken-falso/sendMessage").mock(
        return_value=httpx.Response(200, json={"ok": True, "result": {}})
    )
    telegram.enviar_mensagem("oi", chat_id="42")
    assert rota.called


def test_responder_comandos(monkeypatch):
    monkeypatch.setattr(bot, "top_vagas", lambda **kwargs: [VAGA])
    assert "Top 10" in bot.responder("/top")
    assert "Use assim" in bot.responder("/buscar")
    assert "Busca: java" in bot.responder("/buscar java")
    assert "Comandos" in bot.responder("oi")
