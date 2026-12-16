
import argparse

from src.services.account_import_services import (
    AccountImportService
)

from src.services.recommendation_service import (
    RecommendationService
)

from src.database.connection import initialize_database


def import_command():

    print("\n=== IMPORTATION DU REFERENTIEL NCT ===\n")

    service = AccountImportService()

    service.import_accounts()


def search_command():

    print("\n=== RECHERCHE COMPTABLE NCT ===\n")

    initialize_database()

    service = RecommendationService()

    while True:

        designation = input(
            "\nSaisir une désignation "
            "(ou 'q' pour quitter) : "
        ).strip()

        if designation.lower() in ["q", "quit", "exit"]:
            break

        try:

            result = service.recommend(designation)

            print("\nDésignation :", result["designation"])

            print("\n--- MEILLEURES RECOMMANDATIONS ---\n")

            for index, account in enumerate(
                result["recommendations"],
                start=1
            ):

                print(f"{index}. {account['code']} - "
                      f"{account['intitule']}")

                print(
                    f"   Similarité sémantique : "
                    f"{account['semantic_score']:.2%}"
                )

                print(
                    f"   Similarité lexicale : "
                    f"{account['fuzzy_score']:.2%}"
                )

                print(
                    f"   Score combiné : "
                    f"{account['final_score']:.2%}"
                )

                print()

        except Exception as error:
             import traceback

             print(f"\nErreur : {error}")
             traceback.print_exc()


def main():

    parser = argparse.ArgumentParser(
        description="Moteur de recommandation comptable NCT"
    )

    parser.add_argument(
        "command",
        choices=["import", "search"],
        help="Commande à exécuter"
    )

    args = parser.parse_args()

    if args.command == "import":
        import_command()

    elif args.command == "search":
        search_command()


if __name__ == "__main__":
    main()
