# generate_submission.py

import json

import pandas as pd

from ranking_engine import (
    calculate_final_score
)

from evidence_engine import (
    generate_evidence
)


LIMIT = 100


results = []


with open(

    "data/candidates.jsonl",

    "r",

    encoding="utf-8"

) as f:

    for i, line in enumerate(f):

        if i >= LIMIT:

            break

        candidate = json.loads(

            line

        )

        scores = calculate_final_score(

            candidate

        )

        evidence = generate_evidence(

            candidate,

            scores

        )

        reasoning = (

            ", ".join(

                evidence["strengths"]

            )

            +

            ". "

            +

            ", ".join(

                evidence["concerns"]

            )

        )

        results.append(

            {

                "candidate_id":

                candidate["candidate_id"],

                "raw_score":

                scores["final"],

                "reasoning":

                reasoning

            }

        )


df = pd.DataFrame(

    results

)


# Normalize scores

min_score = df["raw_score"].min()

max_score = df["raw_score"].max()


df["score"] = (

    df["raw_score"]

    -

    min_score

) / (

    max_score

    -

    min_score

)


df = df.sort_values(

    by="score",

    ascending=False

)


df = df.reset_index(

    drop=True

)


df["rank"] = (

    df.index + 1

)


df["score"] = (

    df["score"]

    .round(3)

)


submission = df[

    [

        "candidate_id",

        "rank",

        "score",

        "reasoning"

    ]

]


print()

print(

    submission.head()

)

print()


submission.to_csv(

    "outputs/submission.csv",

    index=False

)


print(

    "Saved outputs/submission.csv"

)