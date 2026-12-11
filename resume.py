import re

import pdfplumber

# Words that count as evidence of a skill. Communication and Aptitude are not checked.
KEYWORDS = {
    "DSA": ["dsa", "data structures?", "algorithms?", "leetcode", "geeksforgeeks", "codechef"],
    "SQL": ["sql", "mysql", "postgresql", "sqlite"],
    "DBMS & SQL": ["sql", "mysql", "dbms", "postgresql", "database"],
    "Python": ["python", "pandas", "numpy"],
    "C++ / Java / Python": [r"c\+\+", "java", "python"],
    "OS & Networks": ["operating systems?", "computer networks?", "linux", "tcp/ip"],
    "Excel": ["excel", "spreadsheets?"],
    "Statistics": ["statistics", "statistical", "hypothesis testing", "probability"],
    "Maths & Statistics": ["statistics", "linear algebra", "calculus", "probability"],
    "Visualisation": ["power ?bi", "tableau", "matplotlib", "seaborn", "dashboards?", "visuali[sz]ation"],
    "ML Concepts": ["machine learning", "scikit-learn", "sklearn", "tensorflow", "pytorch", "regression", "classification"],
    "Projects": ["projects?"],
}


def read_pdf(file):
    with pdfplumber.open(file) as pdf:
        return "\n".join(page.extract_text() or "" for page in pdf.pages)


def has_skill(text, skill):
    return any(re.search(rf"(?<![a-z0-9]){k}(?![a-z0-9+])", text.lower()) for k in KEYWORDS[skill])
