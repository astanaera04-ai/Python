# 🐍 Python — learning path

My Python practice from university courses: from the basics to OOP, iterators/generators,
decorators, unit testing and data analysis with pandas.

> 🎓 The EDA below grew into a full machine-learning project:
> **[student-performance-ml](https://github.com/astanaera04-ai/student-performance-ml)**: an early-warning model
> with leakage-safe pipelines, model comparison, a fairness check, a FastAPI service and a Streamlit demo.
>
> 🤖 Also see my **[Study Tracker Telegram Bot](https://github.com/astanaera04-ai/telegram-bot)** (aiogram 3, SQLite, tests, CI).

## Highlights

| Project | What it shows |
|---|---|
| [**EDA: Student performance**](ML_and_AI_course/Week_4/Bek_Orazbek_34_EDA.ipynb) | Exploratory data analysis of the UCI *Student Alcohol Consumption* dataset: data cleaning and pivot tables on how study time and absences relate to grades. pandas, Jupyter. |
| [**Log analyzer**](univ_assigments/prog_ass_4/log_analyzer) | Small CLI tool that reads a server log, finds ERROR lines and unique IPs. Split into modules (`reader`, `parser`, `filters`), uses a generator, a custom iterator, decorators (`@timer`, `@log_call`) and has unit tests. |
| [**Bank account (OOP)**](ITP/OOP/Bank/BankAccount.py) | Classes and inheritance (`SavingAccount`), deposit / withdraw / transfer, interest, transaction history. |
| [**Advanced Python topics**](univ_assigments/prog_ass_4) | Modules, `unittest`, decorators, iterators, generators, regular expressions. |

## Repository structure

```
ITP/                  # Intro to Programming: data structures, files, functions, OOP
ML_and_AI_course/     # ML & AI course
  ├── Week_1 … Week_3 # Python exercises (strings, lists, dicts, files, functions)
  └── Week_4          # EDA notebook + datasets
univ_assigments/      # Programming assignments 1–4
leetcode/             # LeetCode solutions (#104 Max Depth of Binary Tree, #289 Game of Life)
logical_tasks/        # Small algorithmic puzzles
```

## How to run

```bash
python -m venv .venv && source .venv/bin/activate
pip install pandas jupyter pytest

# Log analyzer and its tests
python univ_assigments/prog_ass_4/log_analyzer/main.py
pytest univ_assigments/prog_ass_4/log_analyzer/tests.py

# EDA notebook
jupyter notebook ML_and_AI_course/Week_4/Bek_Orazbek_34_EDA.ipynb
```

## Skills practised

`Python 3` · `OOP` · `generators & iterators` · `decorators` · `regex` · `file I/O` · `unittest / pytest` ·
`pandas` · `Jupyter` · `algorithms`
