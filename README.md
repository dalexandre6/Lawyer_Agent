This is a complete RAG system for policies in a bank. 
This system is meant to extract policies from pdf files. The project is a complete RAG system, it includes chunking, embeddings, vector database and LLM retrieval.
The project is all python based and uses a local LLM model and qdrant as vector database.

Goal: Make policies accessible to the users.
Example: Can I withdraw 2000 USD in a single day?. 
Response: The RAG will look up the most accurate response (top 2 or 3), based on probabilities determined by ANN/KNN machine learning algorithms to locate neighbors from the vector database.
