# availability_engine.py

def calculate_availability_score(candidate):

    signals = candidate["redrob_signals"]

    score = 0

    if signals["open_to_work_flag"]:

        score += 30

    notice_days = signals["notice_period_days"]

    if notice_days <= 30:

        score += 30

    elif notice_days <= 60:

        score += 20

    else:

        score += 10

    if signals["willing_to_relocate"]:

        score += 20

    if signals["verified_email"]:

        score += 10

    if signals["verified_phone"]:

        score += 10

    return score