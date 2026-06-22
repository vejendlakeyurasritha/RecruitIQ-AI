# red_flag.py

def detect_red_flags(candidate):

    flags = []

    signals = candidate["redrob_signals"]


    if signals["notice_period_days"] > 60:

        flags.append(

            "Long notice period"

        )


    if signals["recruiter_response_rate"] < 0.20:

        flags.append(

            "Low recruiter response rate"

        )


    if signals["last_active_date"] < "2026-03-01":

        flags.append(

            "Inactive profile"

        )


    if signals["github_activity_score"] < 20:

        flags.append(

            "Low GitHub activity"

        )


    if not signals["linkedin_connected"]:

        flags.append(

            "LinkedIn not connected"

        )


    return flags