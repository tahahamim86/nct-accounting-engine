
class RankingEngine:

    SEMANTIC_WEIGHT = 0.80
    FUZZY_WEIGHT = 0.20

    def rank(self, semantic_results, fuzzy_results):

        fuzzy_scores = {
            item["account"]["code"]: item["fuzzy_score"]
            for item in fuzzy_results
        }

        ranked_results = []

        for item in semantic_results:
            account = item["account"]

            semantic_score = item["semantic_score"]
            fuzzy_score = fuzzy_scores.get(account["code"], 0.0)

            final_score = (
                semantic_score * self.SEMANTIC_WEIGHT
                + fuzzy_score * self.FUZZY_WEIGHT
            )

            ranked_results.append({
                "code": account["code"],
                "intitule": account["intitule"],
                "classe": account["classe"],
                "semantic_score": round(semantic_score, 4),
                "fuzzy_score": round(fuzzy_score, 4),
                "final_score": round(final_score, 4)
            })

        return sorted(
            ranked_results,
            key=lambda item: item["final_score"],
            reverse=True
        )
