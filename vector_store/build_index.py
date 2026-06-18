import json
import pickle
import faiss

from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

with open(
    "data/incidents.json",
    "r"
) as f:

    incidents = json.load(f)

texts = [
    item["error"]
    for item in incidents
]

embeddings = model.encode(
    texts
)

dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(
    dimension
)

index.add(
    embeddings
)

faiss.write_index(
    index,
    "vector_store/faiss_index.bin"
)

with open(
    "vector_store/metadata.pkl",
    "wb"
) as f:

    pickle.dump(
        incidents,
        f
    )

print(
    "Index Created Successfully"
)