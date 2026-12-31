-- LogDetective database schema

CREATE TABLE IF NOT EXISTS logs (
    id          BIGSERIAL PRIMARY KEY,
    ts          TIMESTAMPTZ NOT NULL,
    service     TEXT NOT NULL,
    level       TEXT NOT NULL CHECK (level IN ('DEBUG', 'INFO', 'WARN', 'ERROR')),
    message     TEXT NOT NULL,
    error_type  TEXT,
    latency_ms  INTEGER,
    request_id  TEXT
);

CREATE TABLE IF NOT EXISTS metrics (
    id       BIGSERIAL PRIMARY KEY,
    ts       TIMESTAMPTZ NOT NULL,
    service  TEXT NOT NULL,
    metric   TEXT NOT NULL,
    value    DOUBLE PRECISION NOT NULL
);

CREATE TABLE IF NOT EXISTS deployments (
    id           SERIAL PRIMARY KEY,
    ts           TIMESTAMPTZ NOT NULL,
    service      TEXT NOT NULL,
    version      TEXT NOT NULL,
    description  TEXT
);

-- Answer key for evaluation. Agent tools must never read this table.
CREATE TABLE IF NOT EXISTS incidents (
    id           SERIAL PRIMARY KEY,
    name         TEXT NOT NULL,
    start_ts     TIMESTAMPTZ NOT NULL,
    end_ts       TIMESTAMPTZ NOT NULL,
    service      TEXT NOT NULL,
    root_cause   TEXT NOT NULL,
    description  TEXT
);
-- Indexes: speed up the searches the agent's tools will run

CREATE INDEX IF NOT EXISTS idx_logs_service_ts
    ON logs (service, ts);

CREATE INDEX IF NOT EXISTS idx_logs_ts
    ON logs (ts);

CREATE INDEX IF NOT EXISTS idx_metrics_service_metric_ts
    ON metrics (service, metric, ts);

CREATE INDEX IF NOT EXISTS idx_deployments_ts
    ON deployments (ts);