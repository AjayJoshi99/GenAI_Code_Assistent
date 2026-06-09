import time
from huggingface_hub import InferenceClient

from core.config import settings

client = InferenceClient(token=settings.HF_TOKEN)

MODEL_NAME = "BAAI/bge-small-en-v1.5"


def get_embedding(text: str):

    for attempt in range(3):

        try:
            
            return client.feature_extraction(
                text=text,
                model=MODEL_NAME
            )

        except Exception as e:

            print(
                f"Embedding failed. Attempt {attempt+1}/3: {e}"
            )

            time.sleep(2)

    raise RuntimeError(
        "Failed to generate embedding after retries."
    )


def get_embeddings_batch(
    texts: list[str]
):

    for attempt in range(3):

        try:

            return client.feature_extraction(
                text=texts,
                model=MODEL_NAME
            )

        except Exception as e:

            print(
                f"Batch embedding failed. Attempt {attempt+1}/3: {e}"
            )

            time.sleep(2)

    raise RuntimeError(
        "Failed to generate embeddings after retries."
    )