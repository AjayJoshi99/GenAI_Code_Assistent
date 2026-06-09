import chromadb
from utils.embeddings import get_embedding, get_embeddings_batch
from repository.summary_repo import SummaryRepo
from database.db_connectin import get_db_connection


client = chromadb.PersistentClient(
    path="./data/chroma"
)


collection = client.get_or_create_collection(
    name="repo_code"
)


def store_chunks(
    chunks,
    repo_id,
    user_id
):

    documents = [
        doc.page_content
        for doc in chunks
    ]

    print(
        f"Generating embeddings for {len(documents)} chunks..."
    )

    embeddings = get_embeddings_batch(
        documents
    )

    ids = []
    metadatas = []

    for idx, doc in enumerate(chunks):

        ids.append(
            f"{repo_id}_{idx}"
        )

        metadatas.append(
            {
                "repo_id": repo_id,
                "user_id": user_id,
                "file_path": doc.metadata[
                    "file_path"
                ]
            }
        )

    collection.add(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )


def search_code(query, repo_id):

    query_embedding = get_embedding(query)

    return collection.query(
        query_embeddings=[query_embedding],
        n_results=10,
        where={
            "repo_id": repo_id
        },
        include=[
            "documents",
            "metadatas",
            "distances"
        ]
    )
