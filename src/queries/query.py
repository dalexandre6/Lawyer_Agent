from qdrant_client.models import SearchParams
from vectorstore.qdrant_connection import get_client
from embeddings.embedding_policies import generate_embedding

COLLECTION_NAME = "bank_policies"


def query_documents(question, limit=3):

    client = get_client()
    #confirm version of qdrant-client library:
    print(type(client))
    print(dir(client))



    query_embedding = generate_embedding(question)

    #older method to search for documents in the Qdrant collection:
    # results = client.search(
    #     collection_name=COLLECTION_NAME,
    #     query_vector=query_embedding,
    #     limit=limit
    # )

    #newer method to search for documents in the Qdrant collection:
    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_embedding,
        limit=limit
    )





    return results.points






# if __name__ == "__main__":

#     question = input("Ask a question: ")

#     results = query_documents(question)

#     print("\nTop Results:\n")

#     for i, hit in enumerate(results, start=1):

#         print(f"Result #{i}")
#         print(f"Score: {hit.score}")
#         print(f"Source: {hit.payload.get('source')}")
#         print(f"Chunk ID: {hit.payload.get('chunk_id')}")
#         print(f"Text: {hit.payload.get('text')}")
#         print("-" * 80)