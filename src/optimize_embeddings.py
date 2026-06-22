# optimize_embeddings.py

import json

from sentence_transformers import (
    SentenceTransformer
)


model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


def load_candidates():

    candidates = []

    texts = []

    with open(

        "data/candidates.jsonl",

        "r",

        encoding="utf-8"

    ) as f:

        for line in f:

            candidate = json.loads(

                line

            )

            candidates.append(

                candidate

            )

            text = []

            text.append(

                candidate["profile"]["headline"]

            )

            text.append(

                candidate["profile"]["summary"]

            )

            for job in candidate[
                "career_history"
            ]:

                text.append(

                    job["description"]

                )

            texts.append(

                " ".join(text)

            )

    return candidates, texts


def generate_embeddings():

    candidates, texts = load_candidates()

    embeddings = model.encode(

        texts,

        batch_size=64,

        show_progress_bar=True

    )

    return candidates, embeddings