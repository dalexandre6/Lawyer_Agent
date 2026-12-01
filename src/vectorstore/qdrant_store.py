from distro import info
from qdrant_client.models import (
    PointStruct,
    VectorParams,
    Distance
)
from vectorstore.qdrant_connection import get_client
from embeddings.embedding_policies import generate_embedding


# Store the chunks in the Qdrant collection
COLLECTION_NAME = "bank_policies"


# Create a Qdrant collection for storing the embeddings if not exists:
def create_collection_if_not_exists():
    client = get_client()

    collections = client.get_collections().collections
    collection_names = [c.name for c in collections]

    if COLLECTION_NAME not in collection_names:
        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(
                size=768,
                distance=Distance.COSINE
            )
        )

        print(f"Collection '{COLLECTION_NAME}' created.")
    else:
        print(f"Collection '{COLLECTION_NAME}' already exists.")





#Store the chunks in the Qdrant collection
def store_chunks(chunks, source_file):


    #to simplify the calling, verify that the collection exists before storing the chunks, if not create it:

    create_collection_if_not_exists() #calling the function to create the collection if it does not exist.

    client = get_client()
    #quick check to see if the collection exists, if not create it:
    info = client.get_collection("bank_policies")

    print(info.points_count)
    #end of verification of the collection existence, now we can store the chunks in the collection.

    create_collection_if_not_exists()

    points = []

    for idx, chunk in enumerate(chunks):

        embedding = generate_embedding(chunk)

        points.append(
            PointStruct(
                id=idx,
                vector=embedding,
                payload={
                "text": chunk,
                "source": source_file,
                "chunk_id": idx
            }#get the chunk id from the chunk!!! important to store the chunk id in the payload for future reference
            )
        )

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points,
        wait=True
    )

    print(f"{len(points)} vectors stored.")