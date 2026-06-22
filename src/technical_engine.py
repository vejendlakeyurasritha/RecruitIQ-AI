from sentence_transformers import (
    SentenceTransformer
)

from sentence_transformers.util import (
    cos_sim
)

from role_engine import get_blueprint


model = SentenceTransformer(

    "all-MiniLM-L6-v2"

)


jd = get_blueprint()

JD_EMBEDDING = model.encode(

    jd,

    convert_to_tensor=True

)


def calculate_technical_score(

    candidate

):

    texts = []


    texts.append(

        candidate["profile"].get(

            "headline",

            ""

        )

    )


    texts.append(

        candidate["profile"].get(

            "summary",

            ""

        )

    )


    for job in candidate["career_history"]:

        texts.append(

            job.get(

                "description",

                ""

            )

        )


    candidate_text = " ".join(

        texts

    )


    candidate_embedding = model.encode(

        candidate_text,

        convert_to_tensor=True

    )


    similarity = cos_sim(

        JD_EMBEDDING,

        candidate_embedding

    )


    return round(

        similarity.item() * 100,

        2

    )