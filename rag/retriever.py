from services.bedrock_manager import embeddings
from services.pinecone_manager import index


def retrieve_documents(question):

    print("RETRIEVER CALLED")

    print("Embeddings object:", embeddings)

    query_vector = embeddings.embed_query(
        question
    )

    print("EMBEDDING SUCCESS")

    results = index.query(
        vector=query_vector,
        top_k=5,
        include_metadata=True
    )

    return results.matches