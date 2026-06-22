#confidence_engine.py
# confidence_engine.py

def calculate_confidence(scores):

    confidence = (

        scores["technical"] * 0.40

        +

        scores["behavior"] * 0.25

        +

        scores["availability"] * 0.20

        +

        scores["product"] * 0.15

    )

    confidence = min(

        confidence,

        100

    )

    return round(

        confidence,

        2

    )