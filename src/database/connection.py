
import sqlite3

from src.core.config import DATABASE_PATH


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    with get_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS accounts (
                code TEXT PRIMARY KEY,
                intitule TEXT NOT NULL,
                classe INTEGER NOT NULL
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS account_embeddings (
                account_code TEXT PRIMARY KEY,
                embedding BLOB NOT NULL,
                FOREIGN KEY (account_code)
                    REFERENCES accounts(code)
                    ON DELETE CASCADE
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS validated_examples (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                designation TEXT NOT NULL,
                account_code TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (account_code)
                    REFERENCES accounts(code)
            )
        """)
