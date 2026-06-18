import pickle

import faiss

from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

index = faiss.read_index(
    "vector_store/faiss_index.bin"
)

with open(
    "vector_store/metadata.pkl",
    "rb"
) as f:

    metadata = pickle.load(f)


def search_incident(
    query,
    k=1
):

    embedding = model.encode(
        [query]
    )

    distances, indices = index.search(
        embedding,
        k
    )

    return metadata[
        indices[0][0]
    ]