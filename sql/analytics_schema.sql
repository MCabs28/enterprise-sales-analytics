--SCHEMA Creation
CREATE SCHEMA IF NOT EXISTS analytics;

--Check Schema
SELECT schema_name
FROM information_schema.schemata
ORDER BY schema_name;