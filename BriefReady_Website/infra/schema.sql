-- BriefReady PostgreSQL Schema — Tejaswini (Database & Hosting)
CREATE TABLE IF NOT EXISTS briefs (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  share_slug VARCHAR(16) UNIQUE NOT NULL,
  project_type VARCHAR(32) DEFAULT 'website',
  raw_text TEXT NOT NULL,
  analysis_json JSONB NOT NULL,
  edited_brief_md TEXT NOT NULL,
  checklist_json JSONB NOT NULL,
  questions_json JSONB NOT NULL,
  created_at TIMESTAMPTZ DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS telemetry_events (
  id BIGSERIAL PRIMARY KEY,
  latency_ms INTEGER NOT NULL,
  confirmed_count SMALLINT NOT NULL,
  unclear_count SMALLINT NOT NULL,
  missing_count SMALLINT NOT NULL,
  downgraded_quotes SMALLINT DEFAULT 0,
  ephemeral_mode BOOLEAN DEFAULT TRUE,
  created_at TIMESTAMPTZ DEFAULT NOW()
);
