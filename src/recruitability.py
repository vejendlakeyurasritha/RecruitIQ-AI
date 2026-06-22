# recruitability.py

def calculate_recruitability(candidate):

    signals = candidate["redrob_signals"]

    score = 0


    # Open to work

    if signals["open_to_work_flag"]:

        score += 30


    # Recruiter response

    score += (

        signals["recruiter_response_rate"]

        * 30

    )


    # GitHub activity

    score += (

        signals["github_activity_score"]

        * 0.2

    )


    # Interview completion

    score += (

        signals["interview_completion_rate"]

        * 20

    )


    # Notice period

    if signals["notice_period_days"] <= 30:

        score += 10


    return round(

        min(score, 100),

        2

    )