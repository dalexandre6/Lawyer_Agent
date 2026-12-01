from embeddings.embedding_policies import generate_embedding
from ingestion.pdf_loader import load_policy_pdf
from chuncking.policy_chuncking import chunk_policy_text
from queries.query import query_documents
from vectorstore.qdrant_store import create_collection_if_not_exists, store_chunks


#Files:
policy_file = "C:/Users/dalex/Documents/DataSetsProjects/AI_Agents/Policy_Elephant_Bank.pdf"

#Pdf Reading:
# print('...Loading the Elephant Policies Agent..')

# policy_text = load_policy_pdf(policy_file)

# print(policy_text)
# print('...Policy text loaded successfully')

#PDF Chunking:

print('...Chunking the policy text...')
chunks = chunk_policy_text(policy_file)

#old approach:
# print(f"Generated {len(chunks)} chunks")

# for i, chunk in enumerate(chunks[:3]):
#     print(f"\nChunk {i+1}")
#     print(chunk)


print('Latest chunking approach used: chunk_policy_text() from src/chuncking/policy_chuncking.py')
chunks = chunk_policy_text(policy_file)  # Call the chunk_policy_text function to chunk the policy text

print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks):
    print(f"\n--- CHUNK {i} ---")
    print(chunk)

print('...Chunking completed successfully...')


# chunked_policy = chunk_policy_text(policy_file)
# print(chunked_policy)


# Print the Embeddings for the first N chunks:
print('...Generating embeddings for the first N chunks...')
for i, chunk in enumerate(chunks[:3]): #14 are the total chunks...print 3 for testing.
    embedding = generate_embedding(chunk) #from embeddings.embedding_policies import generate_embedding
    print(f"\nEmbedding for Chunk {i+1}:")
    print(embedding)

print('...Embeddings generated successfully for the first N chunks...')
print('total of embeddings generated:', len(embedding))


#store the chunks in the Qdrant collection:
print('...Storing the chunks in the Qdrant collection...')

#create_collection_if_not_exists()

store_chunks(chunks, policy_file) #Already verified that the collection exists before storing the chunks, if not create it.!
print("...Ingestion completed.")

# store_chunks(chunks)

# print("Policy indexed successfully.")

# DEBUG: View all chunks
# print('...Debugging : View all chunks...')

# for i, chunk in enumerate(chunks):
#     print(f"\n--- CHUNK {i} ---")
#     print(chunk)



store_chunks(chunks, policy_file)  # Store the chunks in the Qdrant collection

print("Chunk count completed.")



# Asking questions to the indexed policy:

question = input("Ask a question: ")

results = query_documents(question)

print("\nTop Results:\n")

for i, hit in enumerate(results, start=1):

    print(f"Result #{i}")
    print(f"Score: {hit.score}")
    print(f"Source: {hit.payload.get('source')}")
    print(f"Chunk ID: {hit.payload.get('chunk_id')}")
    print(f"Text: {hit.payload.get('text')}")
    print("-" * 80)

#OPTION 2: SHOW ONLY RESULTS WITH SCORE ABOVE A CERTAIN THRESHOLD (e.g., 0.7):
#THRESHOLD = 0.7
# print("\nTop Results with Score above 0.7:\n")
# if not results:
#     print("No relevant information found in the knowledge base.")
# else:
#     for hit in results:
#         print(f"Score: {hit.score:.3f}")
#         print(hit.payload["text"])
#         print("-" * 80)