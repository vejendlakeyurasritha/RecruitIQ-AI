# candidate_engine.py

def build_candidate_profile(candidate):

    profile = {}

    profile["candidate_id"] = candidate["candidate_id"]

    profile["title"] = candidate["profile"]["current_title"]

    profile["experience"] = candidate["profile"]["years_of_experience"]

    profile["industry"] = candidate["profile"]["current_industry"]

    profile["skills"] = [

        skill["name"]

        for skill in candidate["skills"]

    ]

    profile["career_titles"] = [

        job["title"]

        for job in candidate["career_history"]

    ]

    return profile


if __name__ == "__main__":

    print("Candidate Engine ready.")