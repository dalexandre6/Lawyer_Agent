from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance

# vectorstore/qdrant_connection.py 
def get_client():
    return QdrantClient(
        host="localhost",
        port=6333
    )

def create_collection():

    client = get_client()

    client.recreate_collection(
        collection_name="insurance_policies",
        vectors_config=VectorParams(
            size=768,
            distance=Distance.COSINE
        )
    )

