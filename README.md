# Calculator

A Python 3 calculator used from the Terminal, built step by step in SCCM4910.

## What it will do
Add, subtract, multiply and divide two numbers; display the result.

## How to run it
From Week 3: python3 calculator.py
Run: python3 calculator.py
Operations: + - * / (two numbers)
Enter the first number, operator (+ - * /), then second number.
The program prints Result: followed by the answer.

## Run it with the startup script
Prerequisite: Python 3.
Run `./run.sh` from the calculator folder (or `~/h-drive/calculator/run.sh` from anywhere), then enter a first number, an operator and a second number, e.g. `6`, `*`, `7` gives `Result: 42.0`. Stop the program with Ctrl+C.

## Tests and quality gate
Prerequisite: Python 3, plus the test dependency in `requirements-dev.txt` (`pytest`, installed in the SCCM4910 Python environment).
Run `./check.sh` to run the five calculator tests with `python3 -m pytest -v`. It prints `QUALITY GATE PASSED` and exits 0 only when all five tests pass; a failure gives a non-zero exit status and no success message. Keep the venv active (`source /opt/python-venv/sccm-4910/bin/activate` in the lab) when running the tests.
