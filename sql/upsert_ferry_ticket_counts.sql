-- Upsert so re-running the pipeline updates existing rows instead of failing
-- on the primary key or inserting duplicates.
INSERT INTO ferry_ticket_counts (id_current_run, ticket_timestamp, redemption_count, sales_count)
VALUES (%s, %s, %s, %s)
ON CONFLICT (ticket_timestamp) DO UPDATE SET
    id_current_run   = EXCLUDED.id_current_run,
    redemption_count = EXCLUDED.redemption_count,
    sales_count      = EXCLUDED.sales_count,
    updated_at       = CURRENT_TIMESTAMP;
