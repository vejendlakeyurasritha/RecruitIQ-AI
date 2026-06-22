import sys

sys.path.append("src")

import streamlit as st

import pandas as pd

import json

from ranking_engine import calculate_final_score

from skill_gap import get_skill_gaps

from red_flag import detect_red_flags

from recruitability import (
    calculate_recruitability
)


st.set_page_config(

    page_title="RecruitIQ AI",

    page_icon="🎯",

    layout="wide"

)


# ---------------- HEADER ----------------

st.title("🎯 RecruitIQ AI")

st.subheader(

    "An Explainable AI Recruiter"

)

st.markdown("""

This system ranks candidates using:

- 🧠 Technical Alignment

- 📈 Behavioral Signals

- 🟢 Availability

- 🚀 Product Mindset

Instead of keyword matching.

""")


# ---------------- LOAD SUBMISSION ----------------

submission = pd.read_csv(

    "outputs/submission.csv"

)


# ---------------- METRICS ----------------

col1, col2, col3 = st.columns(3)

col1.metric(

    "Candidates Ranked",

    len(submission)

)

col2.metric(

    "Top Score",

    round(

        submission["score"].max(),

        3

    )

)

col3.metric(

    "Candidates Displayed",

    10

)


# ---------------- TOP CANDIDATES ----------------

st.divider()

st.header("🏆 Top 10 Candidates")

st.dataframe(

    submission.head(10),

    width="stretch"

)


# ---------------- CANDIDATE EXPLORER ----------------

st.divider()

st.header("🔎 Candidate Explorer")

selected_candidate = st.selectbox(

    "Choose Candidate",

    submission["candidate_id"]

)

details = submission[

    submission["candidate_id"]

    == selected_candidate

]

st.write(details)


# ---------------- LOAD FULL CANDIDATE DATA ----------------

selected_candidate_data = None

with open(

    "data/candidates.jsonl",

    "r",

    encoding="utf-8"

) as f:

    for line in f:

        temp = json.loads(line)

        if temp["candidate_id"] == selected_candidate:

            selected_candidate_data = temp

            break


# ---------------- SCORE BREAKDOWN ----------------

st.divider()

st.header("📊 Score Breakdown")

scores = calculate_final_score(

    selected_candidate_data

)

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(

    "Technical",

    scores["technical"]

)

col2.metric(

    "Behavior",

    scores["behavior"]

)

col3.metric(

    "Availability",

    scores["availability"]

)

col4.metric(

    "Product",

    scores["product"]

)

col5.metric(

    "Final",

    scores["final"]

)


# ---------------- SKILL GAP ----------------

st.divider()

st.header("🧩 Skill Gap Analysis")

gaps = get_skill_gaps(

    selected_candidate_data

)

if gaps:

    for gap in gaps:

        st.warning(

            f"⚠ {gap}"

        )

else:

    st.success(

        "No major skill gaps"

    )
# ---------------- RED FLAGS ----------------

st.divider()

st.header("🚨 Red Flag Detection")

flags = detect_red_flags(

    selected_candidate_data

)

if flags:

    for flag in flags:

        st.error(

            f"⚠ {flag}"

        )

else:

    st.success(

        "No major red flags"

    )
# ---------------- RECRUITABILITY ----------------

st.divider()

st.header("🎯 Recruitability Score")

recruitability = (

    calculate_recruitability(

        selected_candidate_data

    )

)

st.metric(

    "Recruitability",

    f"{recruitability}/100"

)


if recruitability >= 80:

    st.success(

        "🔥 Easy to hire"

    )

elif recruitability >= 60:

    st.info(

        "👍 Good candidate"

    )

else:

    st.warning(

        "⚠ May be difficult to hire"

    )

# ---------------- CANDIDATE COMPARISON ----------------

st.divider()

st.header("⚖️ Candidate Comparison")

candidate_1 = st.selectbox(

    "Candidate A",

    submission["candidate_id"],

    key="a"

)

candidate_2 = st.selectbox(

    "Candidate B",

    submission["candidate_id"],

    key="b"

)

candidate_a = submission[

    submission["candidate_id"]

    == candidate_1

]

candidate_b = submission[

    submission["candidate_id"]

    == candidate_2

]

col1, col2 = st.columns(2)

with col1:

    st.subheader("Candidate A")

    st.write(candidate_a)

with col2:

    st.subheader("Candidate B")

    st.write(candidate_b)

score_a = float(

    candidate_a["score"].iloc[0]

)

score_b = float(

    candidate_b["score"].iloc[0]

)

if score_a > score_b:

    winner = candidate_1

elif score_b > score_a:

    winner = candidate_2

else:

    winner = "Tie"

st.success(

    f"🏆 Recommended Candidate: {winner}"

)