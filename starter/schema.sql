-- Coffee Rating database. Safe to run at every app start.
CREATE TABLE IF NOT EXISTS items (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    votes INTEGER NOT NULL DEFAULT 0 CHECK (votes >= 0)
);

INSERT OR IGNORE INTO items (name) VALUES ('Filter Kaapi');
INSERT OR IGNORE INTO items (name) VALUES ('Espresso');
INSERT OR IGNORE INTO items (name) VALUES ('Cappuccino');
INSERT OR IGNORE INTO items (name) VALUES ('Cold Brew');
INSERT OR IGNORE INTO items (name) VALUES ('Cafe Mocha');
INSERT OR IGNORE INTO items (name) VALUES ('Iced Latte');
