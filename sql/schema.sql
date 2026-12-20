-- Bhopal water analytics — SQLite schema (Module 2)
-- Har table mein source_name + source_url hai, taaki har number trace ho sake.

DROP TABLE IF EXISTS supply_sources;
DROP TABLE IF EXISTS demand_capacity;
DROP TABLE IF EXISTS rainfall_normal;
DROP TABLE IF EXISTS lake_levels;

CREATE TABLE supply_sources (
    source      TEXT PRIMARY KEY,
    supply_mld  REAL NOT NULL CHECK (supply_mld > 0),
    note        TEXT,
    source_name TEXT NOT NULL,
    source_url  TEXT NOT NULL
);

CREATE TABLE demand_capacity (
    metric      TEXT PRIMARY KEY,
    value_mld   REAL NOT NULL CHECK (value_mld > 0),
    note        TEXT,
    source_name TEXT NOT NULL,
    source_url  TEXT NOT NULL
);

CREATE TABLE rainfall_normal (
    month              TEXT PRIMARY KEY,
    month_no           INTEGER NOT NULL CHECK (month_no BETWEEN 1 AND 12),
    normal_rainfall_mm REAL NOT NULL CHECK (normal_rainfall_mm >= 0),
    period             TEXT NOT NULL,
    source_name        TEXT NOT NULL,
    source_url         TEXT NOT NULL
);

CREATE TABLE lake_levels (
    water_body  TEXT NOT NULL,
    metric      TEXT NOT NULL,
    value       REAL NOT NULL,
    unit        TEXT NOT NULL,
    note        TEXT,
    source_name TEXT NOT NULL,
    source_url  TEXT NOT NULL,
    PRIMARY KEY (water_body, metric)
);
