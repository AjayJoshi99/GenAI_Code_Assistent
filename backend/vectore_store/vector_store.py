import chromadb
from utils.embeddings import get_embedding
import uuid


client = chromadb.PersistentClient(
    path="./data/chroma"
)


collection = client.get_or_create_collection(
    name="repo_code"
)


def store_chunks(chunks):

    repo_id = str(uuid.uuid4())

    ids = []
    documents = []
    embeddings = []
    metadatas = []

    for idx, doc in enumerate(chunks):

        ids.append(str(idx))

        documents.append(doc.page_content)

        print(f"Generating embedding for chunk {idx}...")

        embeddings.append(
            get_embedding(
                doc.page_content
            )
        )

        metadatas.append(
            {
                "file_path":
                doc.metadata["file_path"],
                 "repo_id": repo_id
            }
        )

    collection.add(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

    return repo_id


def search_code(query, repo_id):

    query_embedding = get_embedding(query)

    return collection.query(
        query_embeddings=[query_embedding],
        n_results=5,
            where={
            "repo_id": repo_id
        }
    )


def get_summary_chunks(limit=800):

    results = collection.get(
        limit=limit,
        include=["documents", "metadatas"]
    )
    print(f"Retrieved {len(results['documents'])} chunks for summary.")
    return results["documents"]