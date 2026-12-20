-- Idempotent: applied when the dev database is first created, and safe to re-apply
-- to an existing one: docker compose exec -T db psql -U paragraf < db/schema.sql
CREATE EXTENSION IF NOT EXISTS vector;
CREATE EXTENSION IF NOT EXISTS unaccent;

-- unaccent() is only STABLE, so it cannot be used in a generated column directly.
-- Naming the dictionary makes the result fixed, which this wrapper declares.
CREATE OR REPLACE FUNCTION immutable_unaccent(text) RETURNS text
    LANGUAGE sql IMMUTABLE PARALLEL SAFE STRICT
    RETURN public.unaccent('public.unaccent'::regdictionary, $1);

CREATE TABLE IF NOT EXISTS chunks (
    id bigserial PRIMARY KEY,
    law text NOT NULL,          -- '185/2015'
    version date NOT NULL,
    anchor text NOT NULL,       -- Slov-Lex element id, 'paragraf-5'
    label text NOT NULL,        -- '§ 5'
    heading text NOT NULL DEFAULT '',
    text text NOT NULL,
    embedding vector(1024),     -- bge-m3
    UNIQUE (law, version, anchor)
);

-- Keyword search (docs/features/search.md). Postgres has no Slovak configuration, so
-- 'simple' (lowercase, no stemming, no stopwords) on accent-free text.
ALTER TABLE chunks ADD COLUMN IF NOT EXISTS tsv tsvector GENERATED ALWAYS AS (
    to_tsvector('simple', immutable_unaccent(label || ' ' || heading || ' ' || text))
) STORED;
CREATE INDEX IF NOT EXISTS chunks_tsv ON chunks USING gin (tsv);
