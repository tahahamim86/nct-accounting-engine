
import re
import unicodedata


class FrenchNormalizer:

    @staticmethod
    def normalize(text: str) -> str:
        if not text:
            return ""

        text = text.lower().strip()

        # Remove accents for lexical matching
        text = unicodedata.normalize("NFKD", text)

        text = "".join(
            char
            for char in text
            if not unicodedata.combining(char)
        )

        # Replace punctuation with spaces
        text = re.sub(r"[^\w\s]", " ", text)

        # Normalize whitespace
        text = re.sub(r"\s+", " ", text)

        return text.strip()

    @staticmethod
    def prepare_for_embedding(text: str) -> str:
        if not text:
            return ""

        # Keep accents and natural French wording
        text = text.lower().strip()

        text = re.sub(r"\s+", " ", text)

        return text
