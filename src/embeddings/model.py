import numpy as np 
from sentence_transformers import SentenceTransformer
from src.core.config import MODEL_NAME

class EmbeddingModel:
    def __init__(self):
            print("[Model] loading embedding model ...")
            self.model = SentenceTransformer(MODEL_NAME)
            print("[MODEL] Model loaded successfully. ")
    def encode(self, text: str) -> np.ndarray:
          if not text.strip():
                raise ValueError("La désignation est vide.")
          embedding = self.model.encode(
                text, 
                normalize_embeddings=True,
                convert_to_numpy=True
          )
          return embedding.astype(np.float32)

    def encode_batch(self, texts: list[str]) -> np.ndarray:
          
          if not texts:
                return np.empty((0,0), dtype =np.float32)
          
          embeddings = self.model.encode(
            texts,
            batch_size=32,
            normalize_embeddings=True,
            convert_to_numpy=True,
            show_progress_bar= True
          )
          return embeddings.astype(np.float32)