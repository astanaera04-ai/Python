# Programming course

Four assignments that go from the first Python program to advanced language features.

| Folder | Topics | Files |
|---|---|---|
| [`01_basics`](01_basics) | Variables, input and output, type conversion, arithmetic (circle area, distance to a point) | `script.py` |
| [`02_loops_and_files`](02_loops_and_files) | Loops, lists and dictionaries (student scores, unique usernames, inventory), creating and reading text and JSON files, a small notes app | `task1.py` … `task9.py` |
| [`03_functions_and_oop`](03_functions_and_oop) | Functions (default arguments, `*args`, `**kwargs`), then classes: a student with GPA, a bank account with transfers, inheritance with animals, a library of books | `task.py` (tasks 1–9) |
| [`04_advanced_python`](04_advanced_python) | Modules and packages, `unittest`, decorators, iterators, generators, regular expressions, plus a **log analyzer** mini-project that combines them | `task1_modules.py` … `task6_regex.py`, `log_analyzer/` |

## Log analyzer

```
log_analyzer/
├── reader.py      # reads the log file line by line with a generator
├── parser.py      # parses a log line into date, level, IP and message
├── filters.py     # ErrorIterator: a custom iterator over ERROR entries
├── decorators.py  # @timer and @log_call
├── main.py        # prints the number of errors and the IPs causing them
└── tests.py       # unit tests
```

```bash
cd 04_advanced_python/log_analyzer
python main.py
pytest tests.py
```
