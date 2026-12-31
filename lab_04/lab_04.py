"""Lab 4. Infix expression to reverse Polish notation and stack evaluation."""

import math
import re


TOKEN = re.compile(r"\d+(?:\.\d*)?|\.\d+|[+*/^()\-]")
PRIORITY = {"+": 1, "-": 1, "*": 2, "/": 2, "u+": 3, "u-": 3, "^": 4}


def tokenize(expression):
    expression = expression.replace("−", "-")
    tokens = []
    position = 0
    while position < len(expression):
        if expression[position].isspace():
            position += 1
            continue
        match = TOKEN.match(expression, position)
        if match is None:
            raise ValueError(f"Invalid symbol at position {position + 1}")
        tokens.append(match.group())
        position = match.end()
    if not tokens:
        raise ValueError("The expression is empty")
    return tokens


def to_rpn(expression):
    output, operators = [], []
    expect_operand = True
    for token in tokenize(expression):
        if token[0].isdigit() or token[0] == ".":
            if not expect_operand:
                raise ValueError("An operator is missing")
            output.append(token)
            expect_operand = False
        elif token == "(":
            if not expect_operand:
                raise ValueError("An operator is required before (")
            operators.append(token)
        elif token == ")":
            if expect_operand:
                raise ValueError("An operand is missing before )")
            while operators and operators[-1] != "(":
                output.append(operators.pop())
            if not operators:
                raise ValueError("Unmatched closing parenthesis")
            operators.pop()
            expect_operand = False
        else:
            if expect_operand:
                if token not in ("+", "-"):
                    raise ValueError("An operand is missing")
                operators.append("u" + token)
                continue
            while operators and operators[-1] != "(":
                top = operators[-1]
                if PRIORITY[top] > PRIORITY[token] or (
                    PRIORITY[top] == PRIORITY[token] and token != "^"
                ):
                    output.append(operators.pop())
                else:
                    break
            operators.append(token)
            expect_operand = True
    if expect_operand:
        raise ValueError("The expression ends without an operand")
    while operators:
        token = operators.pop()
        if token == "(":
            raise ValueError("Unmatched opening parenthesis")
        output.append(token)
    return output


def evaluate_rpn(tokens, trace=None):
    stack = []
    for token in tokens:
        if token not in PRIORITY:
            value = float(token)
        elif token in ("u+", "u-"):
            if not stack:
                raise ValueError("An operand is missing")
            operand = stack.pop()
            value = -operand if token == "u-" else operand
        else:
            if len(stack) < 2:
                raise ValueError("Two operands are required")
            right, left = stack.pop(), stack.pop()
            if token == "+":
                value = left + right
            elif token == "-":
                value = left - right
            elif token == "*":
                value = left * right
            elif token == "/":
                if right == 0:
                    raise ValueError("Division by zero is not allowed")
                value = left / right
            else:
                value = math.pow(left, right)
        if not math.isfinite(value):
            raise ValueError("The result is not a finite real number")
        stack.append(value)
        if trace is not None:
            trace.append((token, stack.copy()))
    if len(stack) != 1:
        raise ValueError("The expression is incomplete")
    return stack[0]


def main():
    expression = input("Enter an expression: ")
    try:
        rpn = to_rpn(expression)
        result = evaluate_rpn(rpn)
    except (ValueError, OverflowError) as error:
        print("Error:", error)
        return 1
    print("RPN:", " ".join(rpn))
    print("Result:", result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
