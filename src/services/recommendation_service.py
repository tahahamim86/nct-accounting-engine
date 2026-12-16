
from src.embeddings.model import EmbeddingModel

from src.database.repository import AccountRepository

from src.processing.french_normalizer import FrenchNormalizer

from src.matching.semantic_matcher import SemanticMatcher

from src.matching.fuzzy_matcher import FuzzyMatcher

from src.matching.ranking_engine import RankingEngine

from src.core.config import TOP_K


class RecommendationService:

    def __init__(self):

        self.embedding_model = EmbeddingModel()

        self.repository = AccountRepository()

        self.semantic_matcher = SemanticMatcher()

        self.fuzzy_matcher = FuzzyMatcher()

        self.ranking_engine = RankingEngine()

    def recommend(self, designation: str):

        designation = (
            FrenchNormalizer.prepare_for_embedding(
                designation
            )
        )

        if not designation:
            raise ValueError(
                "Veuillez saisir une désignation."
            )

        accounts = self.repository.get_all_accounts()

        if not accounts:
            raise RuntimeError(
                "Aucun compte disponible. "
                "Importez d'abord le référentiel NCT."
            )

        query_embedding = self.embedding_model.encode(
            designation
        )

        semantic_results = self.semantic_matcher.search(
            query_embedding,
            accounts
        )

        fuzzy_results = self.fuzzy_matcher.search(
            designation,
            accounts
        )

        ranked_results = self.ranking_engine.rank(
            semantic_results,
            fuzzy_results
        )

        return {
            "designation": designation,
            "recommendations": ranked_results[:TOP_K]
        }
