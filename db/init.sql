-- Runs once when the PostgreSQL data directory is first created
-- (mounted into /docker-entrypoint-initdb.d/ in Docker and Kubernetes).

CREATE TABLE IF NOT EXISTS employees (
    id          SERIAL PRIMARY KEY,
    name        VARCHAR(100) NOT NULL,
    email       VARCHAR(120) NOT NULL UNIQUE,
    department  VARCHAR(50)  NOT NULL,
    role        VARCHAR(50)  NOT NULL,
    created_at  TIMESTAMPTZ  NOT NULL DEFAULT NOW()
);

INSERT INTO employees (name, email, department, role) VALUES
    ('Asha Rao',     'asha.rao@example.com',     'Engineering', 'DevOps Engineer'),
    ('Ravi Kumar',   'ravi.kumar@example.com',   'Engineering', 'Backend Developer'),
    ('Meera Iyer',   'meera.iyer@example.com',   'QA',          'Test Engineer'),
    ('Arjun Nair',   'arjun.nair@example.com',   'Operations',  'Site Reliability Engineer'),
    ('Divya Menon',  'divya.menon@example.com',  'HR',          'HR Manager')
ON CONFLICT (email) DO NOTHING;
