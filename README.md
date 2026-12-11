<div align="center">

# 🎯 PrepPilot

**Know where you stand before placements do.**

[![Live App](https://img.shields.io/badge/Live_App-Open_PrepPilot-0F766E?style=for-the-badge&logo=streamlit&logoColor=white)](https://preppilot-vk18.streamlit.app/)

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)

</div>

![PrepPilot dashboard](screenshots/dashboard.png)

## The problem
B.Tech students often prepare for placements without knowing how ready they are for their target role. PrepPilot turns that into a score, a list of gaps and a weekly plan.

## Features
| Feature | What you get |
|---|---|
| 🧭 Role targets | SDE, Data Analyst and AI/ML Engineer |
| 📊 Readiness score | Weighted score from your skill levels |
| 📝 Quizzes | 5 random questions from a bank of 8 per skill topic |
| 🗓️ Study plan | Weekly hours split across your top 3 gaps |
| 📄 Resume check | Finds which role skills your PDF resume mentions |
| 📈 Progress | Download a CSV and upload it next time |

## How it works
```mermaid
flowchart LR
    A[Pick a role] --> B[Rate skills]
    B --> C[Take quizzes]
    C --> D[Readiness score]
    D --> E[Top 3 gaps]
    E --> F[Weekly study plan]
    G[Upload resume] --> H[Skills found and missing]
```

## Scoring
- Every skill has a **target level** (out of 10) and a **weight** for each role.
- If you take a quiz, your level is the average of your rating and quiz score.
- Readiness = weighted average of `min(level / target, 1)`, so a strong skill cannot hide a weak one.
- Study hours are split in proportion to `gap × weight`.

## Screenshots
| Quiz | Study plan | Resume check |
|---|---|---|
| ![Quiz](screenshots/quiz.png) | ![Study plan](screenshots/plan.png) | ![Resume check](screenshots/resume.png) |

## Run locally
```bash
git clone https://github.com/shaksham2006/PrepPilot.git
cd PrepPilot
pip install -r requirements.txt
streamlit run app.py
```

## Project structure
```
PrepPilot/
├── .streamlit/config.toml   # theme
├── screenshots/
├── app.py                   # interface and scoring
├── quiz.py                  # question bank
├── resume.py                # resume keyword check
└── requirements.txt
```

## Limitations
- Role targets and weights are initial assumptions.
- The resume check matches keywords and does not judge skill level.
- Ratings and quiz scores are lost when the page is refreshed.

## Future scope
- Larger question bank and company-wise targets
- User accounts to save progress
- Mock interviews on weak topics

## Author
**Shaksham Verma**, B.Tech CSE, NIET Greater Noida · [@shaksham2006](https://github.com/shaksham2006)

Built as a Design Thinking-II project.
