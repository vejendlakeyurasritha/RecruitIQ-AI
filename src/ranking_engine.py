# ranking_engine.py

from technical_engine import (
    calculate_technical_score
)

from behavior_engine import (
    calculate_behavior_score
)

from availability_engine import (
    calculate_availability_score
)

from product_engine import (
    calculate_product_score
)


def calculate_final_score(candidate):

    technical = calculate_technical_score(
        candidate
    )

    behavior = calculate_behavior_score(
        candidate
    )

    availability = calculate_availability_score(
        candidate
    )

    product = calculate_product_score(
        candidate
    )

    final = (

        technical * 0.45

        +

        behavior * 0.25

        +

        availability * 0.15

        +

        product * 0.15

    )

    return {

        "technical": technical,

        "behavior": behavior,

        "availability": availability,

        "product": product,

        "final": round(
            final,
            2
        )

    }