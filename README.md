# Python Won't Bite — Part 1

Companion code for the book **_Python Won't Bite, Part 1_** by Nishith Singh ([nishithsingh.com](https://www.nishithsingh.com/)).

Every runnable example in the book, organised chapter by chapter, with the four
end-to-end projects and the worked solutions to every *Your Turn* exercise.
Each file ends with the output printed in the book, and every one of them is
checked automatically against that output.

![Python 3.11](https://img.shields.io/badge/python-3.11-blue)
![Python 3.12](https://img.shields.io/badge/python-3.12-blue)
![Python 3.13](https://img.shields.io/badge/python-3.13-blue)
![Python 3.14](https://img.shields.io/badge/python-3.14-blue)
![Python 3.15](https://img.shields.io/badge/python-3.15-blue)
![License: MIT](https://img.shields.io/badge/license-MIT-green)

## What's inside

- **224 example files** in [`chapters/`](chapters), one folder per chapter
- **55 worked solutions** in [`solutions/`](solutions), matching the chapters
- **4 projects** that build a real report from messy data (Chapters 18, 25, 26, 27)
- **[`verify.py`](verify.py)**, which runs everything and compares it with the book

## Getting started

You need Python 3.11 or newer. Most of the book uses only the standard library.

```bash
git clone https://github.com/nishithsinghcs/python-wont-bite-part1.git
cd python-wont-bite-part1

python -m venv .venv
# Windows:        .venv\Scripts\activate
# macOS / Linux:  source .venv/bin/activate

pip install -r requirements.txt      # only needed for Chapters 12, 20, 22 and 24
```

Then run any example from inside its chapter folder:

```bash
cd chapters/ch10_loops_for_and_while
python 01_the_for_loop_iterate_over_a_sequence.py
```

Run examples from their own folder. Several of them read or write files
(`data.txt`, `sales.csv`, `orders.db`) next to the script.

## How each file is laid out

```python
# Python Won't Bite, Part 1
# Chapter 10: Loops (for and while)          <- where it is in the book
# 1. The for Loop — Iterate Over a Sequence

fruits = ["apple", "banana", "mango"]        <- the code, exactly as printed

for fruit in fruits:
    print(fruit)


# Expected output:                           <- what the book shows
#   apple
#   banana
#   mango
```

A few examples continue from the one before them, such as `y = x` or `Cat(Animal)`.
Those files start with a short block marked
`# --- setup (not printed in the book) ---` so that they run on their own.

## Chapters

| Ch | Chapter | Examples | Solutions |
|---:|---|---:|---:|
| | **Section I. Getting Started** | | |
| 1 | [Python Setup — Local and Online Environment](chapters/ch01_python_setup_local_and_online) | commands | [1](solutions/ch01_python_setup_local_and_online) |
| 2 | [What is Python?](chapters/ch02_what_is_python) | 1 | [1](solutions/ch02_what_is_python) |
| 3 | [Why Python is So Popular](chapters/ch03_why_python_is_so_popular) | 1 | [1](solutions/ch03_why_python_is_so_popular) |
| 4 | [How Python Works Behind the Scenes](chapters/ch04_how_python_works_behind_the_scenes) | 2 | [1](solutions/ch04_how_python_works_behind_the_scenes) |
| 5 | [Python Architecture and Memory Management](chapters/ch05_python_architecture_and_memory) | 6 | [2](solutions/ch05_python_architecture_and_memory) |
| | **Section II. Python Fundamentals** | | |
| 6 | [Variables in Python](chapters/ch06_variables_in_python) | 17 | [2](solutions/ch06_variables_in_python) |
| 7 | [Data Types](chapters/ch07_data_types) | 16 | [3](solutions/ch07_data_types) |
| 8 | [Operators](chapters/ch08_operators) | 8 | [2](solutions/ch08_operators) |
| 9 | [Conditional Statements (if / elif / else)](chapters/ch09_conditional_statements_if_elif_else) | 11 | [3](solutions/ch09_conditional_statements_if_elif_else) |
| 10 | [Loops (for and while)](chapters/ch10_loops_for_and_while) | 15 | [3](solutions/ch10_loops_for_and_while) |
| 11 | [Functions](chapters/ch11_functions) | 15 | [3](solutions/ch11_functions) |
| | **Section III. Organizing Your Code** | | |
| 12 | [Modules and Packages](chapters/ch12_modules_and_packages) | 11 | [2](solutions/ch12_modules_and_packages) |
| 13 | [File Handling](chapters/ch13_file_handling) | 14 | [2](solutions/ch13_file_handling) |
| | **Section IV. Error Handling and OOP** | | |
| 14 | [Exception Handling](chapters/ch14_exception_handling) | 12 | [3](solutions/ch14_exception_handling) |
| 15 | [Object-Oriented Programming (OOP)](chapters/ch15_object_oriented_programming_oop) | 13 | [2](solutions/ch15_object_oriented_programming_oop) |
| | **Section V. Working With Real Data** | | |
| 16 | [The Shape of Real Data](chapters/ch16_the_shape_of_real_data) | 12 | [3](solutions/ch16_the_shape_of_real_data) |
| 17 | [Cleaning Messy Data](chapters/ch17_cleaning_messy_data) | 8 | [3](solutions/ch17_cleaning_messy_data) |
| 18 | [Project — Your First Data Analysis *(project)*](chapters/ch18_project_your_first_data_analysis) | 1 | - |
| 19 | [Loose Ends That Will Trip You Up](chapters/ch19_loose_ends_that_will_trip_you_up) | 14 | [5](solutions/ch19_loose_ends_that_will_trip_you_up) |
| | **Section VI. Tools of the Trade** | | |
| 20 | [Working in a Notebook](chapters/ch20_working_in_a_notebook) | 4 | [2](solutions/ch20_working_in_a_notebook) |
| 21 | [Regular Expressions](chapters/ch21_regular_expressions) | 10 | [3](solutions/ch21_regular_expressions) |
| 22 | [Talking to APIs](chapters/ch22_talking_to_apis) | 11 | [2](solutions/ch22_talking_to_apis) |
| 23 | [Storing Data with SQL](chapters/ch23_storing_data_with_sql) | 9 | [3](solutions/ch23_storing_data_with_sql) |
| 24 | [Testing Your Code](chapters/ch24_testing_your_code) | 10 | [3](solutions/ch24_testing_your_code) |
| | **Section VII. Three More Projects** | | |
| 25 | [Reading the Logs *(project)*](chapters/ch25_reading_the_logs) | 1 | - |
| 26 | [From API to Database *(project)*](chapters/ch26_from_api_to_database) | 1 | - |
| 27 | [The File From Hell — the Capstone *(project)*](chapters/ch27_the_file_from_hell_the_capstone) | 1 | - |

Each chapter folder has its own `README.md` listing its examples, the terminal
commands from that chapter, and any directory layouts or snippets that are
shown for illustration rather than run.

## Checking everything works

```bash
python verify.py            # every example
python verify.py ch18       # just one chapter
python verify.py -v         # show a diff for anything that does not match
```

`verify.py` runs each file in a temporary copy of its folder, so nothing it
creates ends up in your checkout. It compares the printed output line by line
with the book and runs `pytest` on the Chapter 24 test files.

A few things are handled specially:

| Example | What happens |
|---|---|
| `input()` examples | the checker types an answer for you |
| Chapter 4 `dis` listing | bytecode differs between Python versions, so the book shows 3.12; it runs but is not compared |
| Chapter 22 `api.example.com` calls | `example.com` is a placeholder address, so these are skipped; the offline and local-server versions next to them do run |
| Chapter 22 FastAPI server | the checker starts `main.py` with uvicorn and runs `client.py` against it |
| Intentional errors | examples meant to fail, such as invalid variable names or the tuple `TypeError`, must fail with that error |

## Tested on

Every example was run and checked on:

| Python | Result |
|---|---|
| 3.11 | all pass |
| 3.12 | all pass |
| 3.13 | all pass |
| 3.14 | all pass |
| 3.15 | all pass |

## Running the FastAPI example (Chapter 22)

```bash
cd chapters/ch22_talking_to_apis
pip install "fastapi[standard]"
fastapi dev main.py          # leave this running
python client.py             # in a second terminal
```

Then open <http://127.0.0.1:8000/docs> to see the documentation FastAPI writes for you.

## Found a problem?

If an example doesn't behave the way the book says, please
[open an issue](https://github.com/nishithsinghcs/python-wont-bite-part1/issues) and
include your Python version (`python --version`), your operating system and the output you got.

## License

The code in this repository is released under the [MIT License](LICENSE).
Use it, change it, and copy it into your own projects.

The book's text and illustrations are © Nishith Singh, all rights reserved,
and are not part of this repository.
