from confidence_engine import (
    calculate_confidence
)
from evidence_engine import (
    generate_evidence
)
import json

from ranking_engine import (
    calculate_final_score
)


with open(

    "data/candidates.jsonl",

    "r",

    encoding="utf-8"

) as f:

    candidate = json.loads(

        next(f)

    )


scores = calculate_final_score(

    candidate

)
confidence = calculate_confidence(
    scores
)
evidence = generate_evidence(
    candidate,
    scores
)


print()

print(

    "Candidate:",

    candidate["candidate_id"]

)

print()

print(

    "Technical:",

    scores["technical"]

)

print(

    "Behavior:",

    scores["behavior"]

)

print(

    "Availability:",

    scores["availability"]

)

print(

    "Product:",

    scores["product"]

)

print()

print(

    "Final:",

    scores["final"]

)
print()

print("Strengths:")

for item in evidence["strengths"]:

    print("✓", item)

print()

print("Concerns:")

for item in evidence["concerns"]:

    print("⚠", item)
print()

print(

    "Confidence:",

    confidence,

    "%"

)