# product_engine.py

POSITIVE_WORDS = [

    "built",

    "shipped",

    "owned",

    "designed",

    "deployed",

    "launched",

    "led",

    "implemented",

    "created",

    "improved"

]


def calculate_product_score(candidate):

    score = 0

    descriptions = []

    for job in candidate["career_history"]:

        descriptions.append(

            job["description"]

        )

    text = " ".join(

        descriptions

    ).lower()

    for word in POSITIVE_WORDS:

        if word in text:

            score += 10

    return min(score,100)