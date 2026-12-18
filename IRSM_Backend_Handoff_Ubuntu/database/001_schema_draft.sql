-- Draft only. Review before applying to a non-empty or production database.
CREATE EXTENSION IF NOT EXISTS pgcrypto;

CREATE TABLE restaurants (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(150) NOT NULL,
    timezone VARCHAR(64) NOT NULL DEFAULT 'Asia/Jakarta',
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE tables (
    id VARCHAR(20) PRIMARY KEY,
    restaurant_id UUID NOT NULL REFERENCES restaurants(id),
    capacity INTEGER NOT NULL CHECK (capacity > 0),
    roi_config JSONB NOT NULL DEFAULT '{}'::jsonb,
    is_active BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE waiters (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    restaurant_id UUID NOT NULL REFERENCES restaurants(id),
    name VARCHAR(150) NOT NULL,
    is_active BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE video_jobs (
    job_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    restaurant_id UUID NOT NULL REFERENCES restaurants(id),
    status VARCHAR(20) NOT NULL CHECK (status IN ('queued','processing','completed','failed')),
    video_reference TEXT NOT NULL,
    original_filename VARCHAR(255) NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    started_at TIMESTAMPTZ,
    completed_at TIMESTAMPTZ,
    error_message TEXT
);

CREATE TABLE customer_events (
    event_id VARCHAR(64) PRIMARY KEY,
    table_id VARCHAR(20) NOT NULL REFERENCES tables(id),
    video_job_id UUID REFERENCES video_jobs(job_id),
    "timestamp" TIMESTAMPTZ NOT NULL,
    seated_at TIMESTAMPTZ NOT NULL,
    service_started_at TIMESTAMPTZ,
    customers_per_table INTEGER NOT NULL CHECK (customers_per_table > 0),
    occupied_tables INTEGER NOT NULL CHECK (occupied_tables >= 0),
    waiting_tables INTEGER NOT NULL CHECK (waiting_tables >= 0),
    active_waiters INTEGER NOT NULL CHECK (active_waiters >= 0),
    total_customers INTEGER NOT NULL CHECK (total_customers >= 0),
    actual_wait_time NUMERIC(10,2),
    status VARCHAR(20) NOT NULL CHECK (status IN ('waiting','served','completed')),
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CHECK (waiting_tables <= occupied_tables),
    CHECK (service_started_at IS NULL OR service_started_at >= seated_at),
    CHECK (
      (service_started_at IS NULL AND actual_wait_time IS NULL)
      OR (service_started_at IS NOT NULL AND actual_wait_time IS NOT NULL)
    )
);

CREATE INDEX ix_customer_events_timestamp ON customer_events("timestamp");
CREATE INDEX ix_customer_events_table_timestamp ON customer_events(table_id, "timestamp");
CREATE INDEX ix_customer_events_status_timestamp ON customer_events(status, "timestamp");

CREATE TABLE predictions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    event_id VARCHAR(64) NOT NULL REFERENCES customer_events(event_id),
    occupied_tables INTEGER NOT NULL,
    waiting_tables INTEGER NOT NULL,
    active_waiters INTEGER NOT NULL,
    total_customers INTEGER NOT NULL,
    customers_per_table INTEGER NOT NULL,
    hour SMALLINT NOT NULL CHECK (hour BETWEEN 0 AND 23),
    day_type VARCHAR(10) NOT NULL CHECK (day_type IN ('Weekday','Weekend')),
    predicted_wait_time_minutes NUMERIC(10,2) NOT NULL,
    risk_level VARCHAR(10) NOT NULL CHECK (risk_level IN ('Low','Medium','High')),
    delay_threshold_minutes NUMERIC(10,2) NOT NULL,
    is_high_delay_risk BOOLEAN NOT NULL,
    predicted_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
