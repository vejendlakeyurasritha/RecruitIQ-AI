# generate_rankings.py

import json

import time

import pandas as pd

from ranking_engine import (
    calculate_final_score
)


LIMIT = 25000


results = []


start = time.time()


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


        results.append(

            {

                "candidate_id":

                candidate["candidate_id"],


                "final_score":

                scores["final"]

            }

        )


        if (i + 1) % 1000 == 0:

            print(

                f"Processed {i+1}"

            )


end = time.time()


df = pd.DataFrame(

    results

)


df = df.sort_values(

    by="final_score",

    ascending=False

)


df = df.reset_index(

    drop=True

)


df["rank"] = (

    df.index + 1

)


df.to_csv(

    "outputs/top_candidates.csv",

    index=False

)


print()

print(

    df.head()

)

print()

print(

    f"Execution Time: {round(end-start,2)} seconds"

)

print(

    "Saved outputs/top_candidates.csv"

)