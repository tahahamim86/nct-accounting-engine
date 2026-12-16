
import numpy as np

from src.database.connection import get_connection


class AccountRepository:

    @staticmethod
    def save_account(account):
        with get_connection() as connection:
            connection.execute(
                """
                INSERT INTO accounts (code, intitule, classe)
                VALUES (?, ?, ?)
                ON CONFLICT(code) DO UPDATE SET
                    intitule = excluded.intitule,
                    classe = excluded.classe
                """,
                (
                    account["code"],
                    account["intitule"],
                    account["classe"]
                )
            )

    @staticmethod
    def save_embedding(account_code, embedding):
        embedding = np.asarray(
            embedding,
            dtype=np.float32
        )

        with get_connection() as connection:
            connection.execute(
                """
                INSERT INTO account_embeddings
                    (account_code, embedding)
                VALUES (?, ?)
                ON CONFLICT(account_code)
                DO UPDATE SET embedding = excluded.embedding
                """,
                (
                    account_code,
                    sqlite3_binary(embedding)
                )
            )

    @staticmethod
    def get_all_accounts():
        with get_connection() as connection:
            rows = connection.execute("""
                SELECT
                    a.code,
                    a.intitule,
                    a.classe,
                    e.embedding
                FROM accounts a
                JOIN account_embeddings e
                    ON a.code = e.account_code
            """).fetchall()

            accounts = []

            for row in rows:
                accounts.append({
                    "code": row["code"],
                    "intitule": row["intitule"],
                    "classe": row["classe"],
                    "embedding": np.frombuffer(
                        row["embedding"],
                        dtype=np.float32
                    ).copy()
                })

            return accounts

    @staticmethod
    def count_accounts():
        with get_connection() as connection:
            result = connection.execute(
                "SELECT COUNT(*) FROM accounts"
            ).fetchone()

            return result[0]


def sqlite3_binary(array):
    return array.tobytes()
