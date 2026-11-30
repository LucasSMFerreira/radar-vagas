# Changelog

Mudanças relevantes do Radar de Vagas. Formato baseado no [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/), versões em [SemVer](https://semver.org/lang/pt-BR/).

## [0.4.0] - 2026-11-30

### Adicionado
- Hooks de pre-commit com ruff e gitleaks.
- CI com PostgreSQL, testes de integração e relatório de cobertura.
- Seção "Como contribuir" no README.

### Alterado
- Código padronizado com ruff.
- `PALAVRAS_CHAVE` entre aspas no `.env.example`, para funcionar com `source`.

## [0.3.0] -

### Adicionado
- Embeddings das vagas e do perfil com Ollama (nomic-embed-text).
- Ranking por similaridade, sem vagas sênior e com bônus para júnior e estágio.
- Resumo diário no Telegram às 9h, só com vagas inéditas.
- Bot com os comandos /top, /buscar e /ajuda.
- Ollama opcional no Compose (`--profile ollama-local`) para máquinas sem o assistente.

## [0.2.0] -

### Adicionado
- Coletor do Adzuna (vagas no Brasil).
- Fila de tarefas no Redis com RQ, worker e retentativas.
- Coleta agendada com `rq cron`: Remotive às 8h e 18h, Adzuna 3 vezes por dia.

### Alterado
- `limpar_html` movido para `radar/texto.py`.

## [0.1.0] -

### Adicionado
- Modelo `Vaga` e coletor do Remotive.
- Banco PostgreSQL com deduplicação por fonte e id externo.
- Comando `python -m radar.cli coletar remotive`.
