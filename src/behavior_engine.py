# behavior_engine.py

def calculate_behavior_score(candidate):

    signals = candidate["redrob_signals"]

    score = 0

    # Github activity

    score += min(
        signals["github_activity_score"],
        10
    ) * 2

    # Recruiter response

    score += (
        signals["recruiter_response_rate"]
        * 30
    )

    # Interview completion

    score += (
        signals["interview_completion_rate"]
        * 30
    )

    # Offer acceptance

    score += (
        signals["offer_acceptance_rate"]
        * 20
    )

    return round(score,2)