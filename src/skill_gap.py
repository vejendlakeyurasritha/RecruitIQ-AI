# skill_gap.py

JD_SKILLS = [

    "embeddings",

    "retrieval",

    "ranking",

    "evaluation frameworks",

    "a/b testing",

    "hybrid search",

    "vector databases",

    "llm integration",

    "python"

]


def get_skill_gaps(candidate):

    candidate_text = []


    candidate_text.append(

        candidate["profile"]["headline"]

    )

    candidate_text.append(

        candidate["profile"]["summary"]

    )


    for job in candidate["career_history"]:

        candidate_text.append(

            job["description"]

        )


    text = " ".join(

        candidate_text

    ).lower()


    gaps = []


    for skill in JD_SKILLS:

        if skill not in text:

            gaps.append(

                skill

            )


    return gaps[:5]