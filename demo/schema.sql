-- Standalone teaching schema for a fresh SQLite in-memory database.
-- Names and columns are illustrative. This is not the team's Oracle DDL.
PRAGMA foreign_keys = ON;

CREATE TABLE customer (
    customer_id INTEGER PRIMARY KEY,
    display_name TEXT NOT NULL
);

CREATE TABLE dining_table (
    table_id INTEGER PRIMARY KEY,
    seats INTEGER NOT NULL CHECK (seats > 0)
);

CREATE TABLE reservation (
    booking_id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customer(customer_id),
    table_id INTEGER NOT NULL REFERENCES dining_table(table_id),
    starts_at TEXT NOT NULL,
    UNIQUE (table_id, starts_at)
);

INSERT INTO customer VALUES (42, 'Sample guest');
INSERT INTO dining_table VALUES (7, 4);
