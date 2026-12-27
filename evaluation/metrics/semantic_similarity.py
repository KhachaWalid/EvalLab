from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


class SemanticSimilarity:

    def __init__(
        self,
        model_name: str = "sentence-transformers/all-MiniLM-L6-v2"
    ):
        self.model = SentenceTransformer(model_name)

    def calculate(
        self,
        prediction: str,
        reference: str
    ) -> float:

        embeddings = self.model.encode(
            [prediction, reference]
        )

        similarity = cosine_similarity(
            [embeddings[0]],
            [embeddings[1]]
        )

        return float(similarity[0][0])