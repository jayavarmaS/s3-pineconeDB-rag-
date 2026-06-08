import uuid

from services.pinecone_manager import index
from services.bedrock_manager import embeddings


def upsert_chunks(chunks, source):

    vectors = []

    for chunk_no, chunk in enumerate(chunks):

        embedding = embeddings.embed_query(chunk)

        vectors.append(
            {
                "id": str(uuid.uuid4()),
                "values": embedding,
                "metadata": {
                    "source": source,
                    "s3_key": source,
                    "chunk_no": chunk_no,
                    "text": chunk,
                },
            }
        )

    index.upsert(vectors=vectors)

    print(
        f"Successfully inserted {len(vectors)} vectors"
    )
