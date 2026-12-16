
import json

from src.core.config import NCT_JSON_PATH

from src.database.repository import AccountRepository

from src.embeddings.model import EmbeddingModel

from src.database.connection import initialize_database


class AccountImportService:

    def __init__(self):

        self.repository = AccountRepository()

        self.embedding_model = EmbeddingModel()

    def import_accounts(self):

        initialize_database()

        if not NCT_JSON_PATH.exists():
            raise FileNotFoundError(
                f"Fichier introuvable : {NCT_JSON_PATH}"
            )

        with open(
            NCT_JSON_PATH,
            "r",
            encoding="utf-8"
        ) as file:

            accounts = json.load(file)

        if not isinstance(accounts, list):
            raise ValueError(
                "Le fichier JSON doit contenir une liste de comptes."
            )

        validated_accounts = []
        seen_codes = set()

        for account in accounts:

            code = str(account["code"]).strip()

            label = str(account["intitule"]).strip()

            classe = int(account["classe"])

            if not code or not label:
                raise ValueError(
                    "Code ou intitulé vide."
                )

            if code in seen_codes:
                raise ValueError(
                    f"Code NCT en double : {code}"
                )

            if classe not in range(1, 10):
                raise ValueError(
                    f"Classe invalide pour {code}."
                )

            seen_codes.add(code)

            validated_accounts.append({
                "code": code,
                "intitule": label,
                "classe": classe
            })

        # Generate embeddings in batches
        labels = [
            account["intitule"]
            for account in validated_accounts
        ]

        embeddings = self.embedding_model.encode_batch(
            labels
        )

        for account, embedding in zip(
            validated_accounts,
            embeddings
        ):

            self.repository.save_account(account)

            self.repository.save_embedding(
                account["code"],
                embedding
            )

        print(
            f"[IMPORT] {len(validated_accounts)} "
            "comptes importés avec succès."
        )
