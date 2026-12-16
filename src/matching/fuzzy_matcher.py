from rapidfuzz import fuzz

from src.processing.french_normalizer import FrenchNormalizer

class FuzzyMatcher:

    def calculate_similarity(
            self,
            designation: str,
            account_label: str,
    ) -> float:
        query = FrenchNormalizer.normalize(designation)
        label = FrenchNormalizer.normalize(account_label)
        score = fuzz.token_ratio(
            query,
            label
        )
        return score / 100.0 
    def search(self, designation , accounts):

        results = []
        for account in accounts:
            score = self.calculate_similarity(
                designation,
                account["intitule"]
            )
            results.append(
                {
                    "account": account,
                    "fuzzy_score":score
                }
            )
            return sorted(
                results,
                key=lambda item:item["fuzzy_score"],
                reverse=True
            )