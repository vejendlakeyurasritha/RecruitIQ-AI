# batch_technical_engine.py

from sentence_transformers import (
    SentenceTransformer
)

from sentence_transformers.util import (
    cos_sim
)

from role_engine import (
    get_blueprint
)


model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


JD = get_blueprint()

JD_EMBEDDING = model.encode(
    JD,
    convert_to_tensor=True
)


def batch_calculate_scores(
    candidates
):

    texts = []

    for candidate in candidates:

        candidate_text = []

        candidate_text.append(

            candidate["profile"]["headline"]

        )

        candidate_text.append(

            candidate["profile"]["summary"]

        )

        for job in candidate[
            "career_history"
        ]:

            candidate_text.append(

                job["description"]

            )

        texts.append(

            " ".join(
                candidate_text
            )

        )

    embeddings = model.encode(

        texts,

        convert_to_tensor=True,

        batch_size=64

    )

    similarities = cos_sim(

        JD_EMBEDDING,

        embeddings

    )[0]

    return [

        round(

            similarity.item() * 100,

            2

        )

        for similarity

        in similarities

    ]