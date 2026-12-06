CREATE TABLE IF NOT EXISTS articles (
    id INTEGER PRIMARY KEY,
    platform TEXT NOT NULL,
    article_id TEXT NOT NULL,
    category TEXT NOT NULL DEFAULT 'unclassified',
    title TEXT NOT NULL,
    url TEXT NOT NULL,
    published_at TEXT,
    updated_at TEXT,
    tags TEXT NOT NULL DEFAULT '[]',
    body TEXT NOT NULL,
    body_format TEXT NOT NULL DEFAULT 'markdown',
    body_markdown TEXT NOT NULL,
    content_hash TEXT NOT NULL,
    first_fetched_at TEXT NOT NULL,
    last_fetched_at TEXT NOT NULL,
    last_changed_at TEXT NOT NULL,
    is_deleted_candidate INTEGER NOT NULL DEFAULT 0 CHECK (is_deleted_candidate IN (0,1)),
    deleted_candidate_at TEXT,
    deleted_candidate_reason TEXT,
    memo TEXT NOT NULL DEFAULT '',
    raw_data TEXT NOT NULL,
    UNIQUE(platform, article_id)
);
CREATE INDEX IF NOT EXISTS articles_category ON articles(category);
CREATE INDEX IF NOT EXISTS articles_published_at ON articles(published_at);
