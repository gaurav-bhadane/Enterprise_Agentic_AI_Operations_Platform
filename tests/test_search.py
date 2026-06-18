from vector_store.search import search_incident

result = search_incident(
    "Out Of Memory Error"
)

print(result)