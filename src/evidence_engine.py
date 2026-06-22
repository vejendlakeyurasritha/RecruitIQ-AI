# evidence_engine.py

def generate_evidence(candidate, scores):

    strengths = []

    concerns = []

    # Technical

    if scores["technical"] >= 50:

        strengths.append(

            "Strong technical alignment"

        )

    else:

        concerns.append(

            "Technical alignment could be stronger"

        )

    # Behavior

    if scores["behavior"] >= 60:

        strengths.append(

            "Highly active candidate"

        )

    else:

        concerns.append(

            "Low engagement signals"

        )

    # Availability

    if scores["availability"] >= 60:

        strengths.append(

            "Good availability"

        )

    else:

        concerns.append(

            "Long onboarding time"

        )

    # Product

    if scores["product"] >= 40:

        strengths.append(

            "Strong builder mindset"

        )

    else:

        concerns.append(

            "Limited product ownership signals"

        )

    return {

        "strengths": strengths,

        "concerns": concerns

    }