CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE chunks (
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
