import random
from datetime import date

import pandas as pd
import streamlit as st

from quiz import ALIAS, BANK
from resume import KEYWORDS, has_skill, read_pdf

# Target level (out of 10) and weight of each skill, per role.
# These are starting assumptions: refine them after talking to students and seniors.
ROLES = {
    "SDE": {"DSA": (8, 5), "C++ / Java / Python": (7, 4), "DBMS & SQL": (6, 3),
            "OS & Networks": (6, 3), "Projects": (7, 4), "Aptitude": (6, 2), "Communication": (6, 2)},
    "Data Analyst": {"SQL": (8, 5), "Python": (7, 4), "Excel": (7, 3), "Statistics": (7, 4),
                     "Visualisation": (7, 3), "Projects": (7, 4), "Aptitude": (7, 2), "Communication": (7, 3)},
    "AI/ML Engineer": {"Python": (8, 5), "ML Concepts": (8, 5), "Maths & Statistics": (7, 4),
                       "DSA": (6, 3), "SQL": (6, 2), "Projects": (8, 5), "Communication": (6, 2)},
}

TIPS = {
    "DSA": "Solve 2 problems a day, one topic per week.",
    "SQL": "Practise joins, GROUP BY and window functions.",
    "DBMS & SQL": "Revise normalisation and transactions, then practise joins.",
    "Python": "Write small programs using lists, dicts and functions.",
    "C++ / Java / Python": "Revise OOP and the standard library in one language.",
    "OS & Networks": "Revise processes, memory, TCP/IP and DNS.",
    "Excel": "Build one report with pivot tables and lookups.",
    "Statistics": "Revise distributions and hypothesis testing.",
    "Maths & Statistics": "Revise linear algebra, probability and gradients.",
    "ML Concepts": "Compare 3 models on one dataset and explain the metrics.",
    "Visualisation": "Make one dashboard from a public dataset.",
    "Projects": "Finish one project, deploy it and write a README.",
    "Aptitude": "Take one timed test every week.",
    "Communication": "Explain a project aloud in 2 minutes and record it.",
}

st.set_page_config(page_title="Placement Readiness Tracker", page_icon="🎯", layout="wide")
st.markdown("""<style>
.banner{background:#14303A;color:#fff;padding:1.5rem 1.8rem;border-radius:14px;margin-bottom:1rem}
.banner h1{color:#fff;margin:0;padding:0;font-size:2rem}
.banner p{margin:.4rem 0 0;color:#B9D8D6}
</style>
<div class="banner"><h1>Placement Readiness Tracker</h1>
<p>Rate yourself, test yourself, then follow a weekly plan.</p></div>""", unsafe_allow_html=True)

# Keep slider ratings when the student switches roles.
for k in list(st.session_state):
    if str(k).startswith(tuple(f"{r}-" for r in ROLES)):
        st.session_state[k] = st.session_state[k]

left, right = st.columns(2)
role = left.selectbox("Target role", list(ROLES))
hours = right.slider("Study hours per week", 3, 40, 12)
skills = ROLES[role]
scores = st.session_state.setdefault("quiz", {})
summary = st.container()
rate_tab, quiz_tab, plan_tab, progress_tab, resume_tab = st.tabs(["Rate skills", "Take quizzes", "Study plan", "Progress", "Resume check"])

with rate_tab:
    st.caption("0 = not started, 5 = know the basics, 10 = can handle interview questions")
    cols = st.columns(2)
    ratings = {s: cols[i % 2].slider(s, 0, 10, 3, key=f"{role}-{s}") if f"{role}-{s}" not in st.session_state else cols[i % 2].slider(s, 0, 10, key=f"{role}-{s}") for i, s in enumerate(skills)}

with quiz_tab:
    quizzable = [s for s in skills if ALIAS.get(s, s) in BANK]
    skill = st.selectbox("Skill to test", quizzable)
    bank = ALIAS.get(skill, skill)
    picked = st.session_state.setdefault("picked", {})
    if st.button("New questions") or bank not in picked:
        picked[bank] = random.sample(BANK[bank], 5)
    questions = picked[bank]
    with st.form(f"form-{bank}"):
        answers = [st.radio(q, o, index=None, key=f"{bank}-{q}") for q, o, _ in questions]
        if st.form_submit_button("Check my answers"):
            if None in answers:
                st.warning("Answer all the questions first.")
            else:
                right = sum(x == c for x, (_, _, c) in zip(answers, questions))
                scores[bank] = round(10 * right / len(answers))
                st.success(f"You got {right} of {len(answers)} right. Your readiness is updated.")

# A taken quiz counts as much as the self-rating.
levels = {}
for s in skills:
    q = scores.get(ALIAS.get(s, s))
    levels[s] = ratings[s] if q is None else round((ratings[s] + q) / 2, 1)

total = sum(w for _, w in skills.values())
score = round(100 * sum(w * min(levels[s] / t, 1) for s, (t, w) in skills.items()) / total)
gaps = {s: max(t - levels[s], 0) * w for s, (t, w) in skills.items()}
top = sorted((s for s in gaps if gaps[s] > 0), key=gaps.get, reverse=True)[:3]

with summary:
    a, b, c = st.columns(3)
    a.metric("Readiness", f"{score}%", border=True)
    b.metric("Skills at target", f"{sum(g == 0 for g in gaps.values())} of {len(skills)}", border=True)
    c.metric("Biggest gap", top[0] if top else "None", border=True)
    st.progress(score / 100)

with plan_tab:
    if top:
        weight = sum(gaps[s] for s in top)
        plan = pd.DataFrame([{"Skill": s, "Hours this week": round(hours * gaps[s] / weight, 1),
                              "What to do": TIPS[s]} for s in top])
        st.write("Your hours are split by the size of each gap.")
        st.dataframe(plan, hide_index=True)
        st.download_button("Download plan", plan.to_csv(index=False), "study_plan.csv", "text/csv")
    else:
        st.success("You meet every target. Spend this week on mock interviews.")

with progress_tab:
    st.bar_chart(pd.DataFrame({"Your level": levels, "Target": {s: t for s, (t, _) in skills.items()}}),
                 stack=False, color=["#0F766E", "#E0A100"])
    st.caption("Upload your last progress file, then download the updated one.")
    old = st.file_uploader("Previous progress file (optional)", type="csv")

    history = pd.DataFrame(columns=["date", "role", "score"])
    if old:
        try:
            history = pd.read_csv(old)[["date", "role", "score"]]
            history["score"] = pd.to_numeric(history["score"])
        except Exception:
            st.error("Couldn't read that file. Upload a CSV downloaded from this app.")

    today = pd.DataFrame([{"date": date.today().isoformat(), "role": role, "score": score}])
    history = today if history.empty else pd.concat([history, today], ignore_index=True)
    history = history.drop_duplicates(["date", "role"], keep="last")

    mine = history[history["role"] == role]
    if len(mine) > 1:
        st.line_chart(mine, x="date", y="score")

    st.download_button("Download progress", history.to_csv(index=False), "progress.csv", "text/csv")

with resume_tab:
    st.caption("Your resume is read to find skill keywords. The app does not save it.")
    cv = st.file_uploader("Resume (PDF)", type="pdf")
    if cv:
        try:
            text = read_pdf(cv)
        except Exception:
            text = None
        if not text or not text.strip():
            st.error("No text found. Upload a text-based PDF, not a scan or photo.")
        else:
            checked = [s for s in skills if s in KEYWORDS]
            found = [s for s in checked if has_skill(text, s)]
            missing = [s for s in checked if s not in found]
            st.metric(f"{role} skills your resume mentions", f"{len(found)} of {len(checked)}")
            if found:
                st.success("Found: " + ", ".join(found))
            if missing:
                st.warning("Not found: " + ", ".join(missing))
            for s in missing:
                if ratings[s] >= 7:
                    st.write(f"You rated **{s}** {ratings[s]}/10 but your resume doesn't show it. Add proof if you have it.")
            st.caption("This is a keyword check, so it can't judge how well you know a skill.")
