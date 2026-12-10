"""Exam Answer Machine.

Reads exam.uraz (numbered questions, each an arithmetic expression with
four choices A-D), works out each answer using calculator.py, and prints
the answer key.
"""

import ast
import pathlib

from calculator import add, divide, multiply, subtract

OPS = {ast.Add: add, ast.Sub: subtract, ast.Mult: multiply, ast.Div: divide}


def evaluate(node):
    if isinstance(node, ast.Expression):
        return evaluate(node.body)
    if isinstance(node, ast.Constant):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in OPS:
        return OPS[type(node.op)](evaluate(node.left), evaluate(node.right))
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        return -evaluate(node.operand)
    raise ValueError("Unsupported expression: " + ast.dump(node))


def format_number(value):
    return str(int(value)) if float(value).is_integer() else str(value)


def answers(path):
    questions, current = {}, None
    for line in pathlib.Path(path).read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        if line[0].isdigit() and ". " in line:
            number, text = line.split(". ", 1)
            current = {"number": int(number), "expression": text.split("=")[0].strip(), "choices": {}}
            questions[current["number"]] = current
        elif len(line) >= 3 and line[1] == "." and line[0] in "ABCD":
            current["choices"][line[0]] = float(line[3:].strip())
    key = []
    for number in sorted(questions):
        q = questions[number]
        result = evaluate(ast.parse(q["expression"], mode="eval"))
        letter = next(k for k, v in q["choices"].items() if v == result)
        key.append((number, letter, format_number(result)))
    return key


def main():
    here = pathlib.Path(__file__).parent
    print("Answer key")
    for number, letter, value in answers(here / "exam.uraz"):
        print(f"{number}. {letter} ({value})")


if __name__ == "__main__":
    main()
