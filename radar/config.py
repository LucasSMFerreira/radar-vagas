import os

from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+psycopg://radar:radar@127.0.0.1:5433/radar")

ADZUNA_APP_ID = os.getenv("ADZUNA_APP_ID", "")
ADZUNA_APP_KEY = os.getenv("ADZUNA_APP_KEY", "")
PALAVRAS_CHAVE = os.getenv("PALAVRAS_CHAVE", "python java backend fastapi django")

REDIS_URL = os.getenv("REDIS_URL", "redis://127.0.0.1:6379/0")
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://127.0.0.1:11434")

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN", "")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "")

UPTIME_KUMA_PUSH_URL = os.getenv("UPTIME_KUMA_PUSH_URL", "")
