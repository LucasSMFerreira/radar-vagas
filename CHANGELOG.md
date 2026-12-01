# Changelog

Mudanças relevantes do Radar de Vagas. Formato baseado no [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/), versões em [SemVer](https://semver.org/lang/pt-BR/).

## [1.1.0] - 2026-11-30

### Adicionado
- Ranking só com títulos da área (desenvolvimento, dados, automação e IA) e sem cargos acima de júnior.
- Bônus para vagas remotas ou no estado do Rio de Janeiro.

### Alterado
- Perfil de exemplo mais completo, em português e inglês.
- Remotive: só entram vagas que aceitam candidatos do Brasil (configurável em `LOCAIS_ACEITOS`).

## [1.0.0] - 2026-11-30

### Adicionado
- Containers de produção para worker, agendador e bot, com reinício automático.
- Ollama próprio no Compose (profile `ollama-local`) e arquivo `docker-compose.homelab.yml` para usar o Ollama do assistente.
- Monitoramento da coleta com Uptime Kuma e alerta no Telegram.
- Deploy automático a cada tag de versão, num runner com o rótulo `radar-deploy`.

## [0.4.0] - 2026-11-30

### Adicionado
- Hooks de pre-commit com ruff e gitleaks.
- CI com PostgreSQL, testes de integração e relatório de cobertura.
- Seção "Como contribuir" no README.

### Alterado
- Código padronizado com ruff.
- `PALAVRAS_CHAVE` entre aspas no `.env.example`, para funcionar com `source`.

## [0.3.0] - 2026-11-30

### Adicionado
- Embeddings das vagas e do perfil com Ollama (nomic-embed-text).
- Ranking por similaridade, sem vagas sênior e com bônus para júnior e estágio.
- Resumo diário no Telegram às 9h, só com vagas inéditas.
- Bot com os comandos /top, /buscar e /ajuda.
- Ollama opcional no Compose (`--profile ollama-local`) para máquinas sem o assistente.

## [0.2.0] - 2026-11-30

### Adicionado
- Coletor do Adzuna (vagas no Brasil).
- Fila de tarefas no Redis com RQ, worker e retentativas.
- Coleta agendada com `rq cron`: Remotive às 8h e 18h,
