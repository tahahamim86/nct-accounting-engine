
import numpy as np


class SemanticMatcher:

    @staticmethod
    def calculate_similarity(query_embedding, account_embedding):
        similarity = np.dot(query_embedding, account_embedding)
        return float(np.clip(similarity, -1.0, 1.0))

    def search(self, query_embedding, accounts):
        results = []

        for account in accounts:
            score = self.calculate_similarity(
                query_embedding,
                account["embedding"]
            )

            results.append({
                "account": account,
                "semantic_score": score
            })

        return sorted(
            results,
            key=lambda item: item["semantic_score"],
            reverse=True
        )
