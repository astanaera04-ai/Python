# 🐍 Python and data analysis

My Python work from university, organised by course: core Python, files, NumPy, pandas,
data visualisation, exploratory data analysis (EDA) and an advanced-Python course with OOP,
decorators, generators and unit tests.

> 🎓 My student-performance EDA grew into a machine-learning project:
> **[student-performance-ml](https://github.com/astanaera04-ai/student-performance-ml)**. It cleans the data,
> compares three models and has a Streamlit demo.
>
> 🤖 Also see my **[Study Tracker Telegram Bot](https://github.com/astanaera04-ai/telegram-bot)** (aiogram 3, SQLite, tests, CI).

## Highlights

| Project | What it shows |
|---|---|
| [**Netflix catalogue analysis**](ML_and_AI_course/Midterm/Netflix_midterm_full.ipynb) | Midterm project: load and clean the Netflix titles dataset (missing values, duplicates), filter and group it, compute statistics with NumPy and draw four charts. pandas, NumPy, matplotlib, seaborn. |
| [**EDA: student performance**](ML_and_AI_course/Week4_EDA/Bek_Orazbek_34_EDA.ipynb) | Exploratory analysis of the UCI *Student Performance* dataset: cleaning and pivot tables on how study time and absences relate to grades ([part 2](ML_and_AI_course/Week5_Pandas/Bek_Orazbek_34_EDA2.ipynb)). |
| [**Log analyzer**](programming_course/04_advanced_python/log_analyzer) | Small command-line tool that reads a server log and finds ERROR lines and the IPs causing them. Split into modules, uses a generator, a custom iterator and decorators (`@timer`, `@log_call`), with unit tests. |
| [**Bank account (OOP)**](ITP/OOP/Bank/BankAccount.py) | Classes and inheritance (`SavingAccount`), deposit, withdraw, transfer, interest and transaction history. |

## Repository structure

| Folder | Course / topic | What is inside |
|---|---|---|
| [`ML_and_AI_course/`](ML_and_AI_course) | Machine Learning & AI | Weekly assignments: core Python (50 tasks), files (CSV, JSON, TXT), NumPy, EDA, pandas, and the Netflix midterm |
| [`ML_practice/`](ML_practice) | Self-study | Practice with matplotlib (bar, pie, histogram, scatter, subplots), pandas and seaborn |
| [`programming_course/`](programming_course) | Programming | Four assignments, from the basics to advanced Python |
| [`ITP/`](ITP) | Introduction to Programming | Data structures (lists, dicts, sets, tuples, strings, comprehensions), exceptions, functions, files, OOP |
| [`leetcode/`](leetcode) | Algorithms | #104 Maximum Depth of Binary Tree, #289 Game of Life |
| [`logical_tasks/`](logical_tasks) | Algorithms | Small logic puzzles |
| [`bot/`](bot) | Project | Early version of my Telegram study bot (the full version is in [telegram-bot](https://github.com/astanaera04-ai/telegram-bot)) |

Each course folder has its own README with a short description of every assignment.

## How to run

```bash
python -m venv .venv && source .venv/bin/activate
pip install pandas numpy matplotlib seaborn jupyter pytest

# Log analyzer and its tests
cd programming_course/04_advanced_python/log_analyzer
python main.py
pytest tests.py
cd -

# Notebooks
jupyter notebook ML_and_AI_course/Midterm/Netflix_midterm_full.ipynb
```

## Skills practised

`Python 3` · `pandas` · `NumPy` · `matplotlib` · `seaborn` · `Jupyter` · `data cleaning` · `EDA` ·
`OOP` · `generators & iterators` · `decorators` · `regex` · `file I/O (CSV, JSON)` · `unittest / pytest`
