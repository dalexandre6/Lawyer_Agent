from ollama import embed

#Generate Embeddings for the given text using the Ollama API:
def generate_embedding(text: str):

    response = embed(
        model="nomic-embed-text", #use for embedding generation.
        input=text
    )
   

    return response["embeddings"][0]
