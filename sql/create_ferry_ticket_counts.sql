CREATE TABLE IF NOT EXISTS ferry_ticket_counts (
    id_current_run   INTEGER     NOT NULL,
    ticket_timestamp TIMESTAMP   NOT NULL PRIMARY KEY,
    redemption_count INTEGER     NOT NULL,
    sales_count      INTEGER     NOT NULL,
    created_at       TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at       TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);
