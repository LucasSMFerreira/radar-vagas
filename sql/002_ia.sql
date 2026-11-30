CREATE EXTENSION IF NOT EXISTS vector;

ALTER TABLE vagas ADD COLUMN IF NOT EXISTS embedding vector(768);
ALTER TABLE vagas ADD COLUMN IF NOT EXISTS enviada_em TIMESTAMPTZ;

CREATE TABLE IF NOT EXISTS perfil (
    id            INT PRIMARY KEY DEFAULT 1 CHECK (id = 1),
    texto         TEXT NOT NULL,
    embedding     vector(768) NOT NULL,
    atualizado_em TIMESTAMPTZ NOT NULL DEFAULT now()
);
