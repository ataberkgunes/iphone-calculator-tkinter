"""Arithmetic evaluation and calculator state, independent of the GUI."""

import ast
import math
import operator


OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
}
SYMBOLS = "+-*/%"
MAX_EXPRESSION_LENGTH = 256


def evaluate(expression):
    """Evaluate arithmetic only; calls, names and other syntax are rejected."""
    if len(expression) > MAX_EXPRESSION_LENGTH:
        raise ValueError("Expression is too long")

    def visit(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            result = node.value
        elif isinstance(node, ast.BinOp) and type(node.op) in OPERATORS:
            result = OPERATORS[type(node.op)](visit(node.left), visit(node.right))
        elif isinstance(node, ast.UnaryOp) and type(node.op) in (ast.UAdd, ast.USub):
            value = visit(node.operand)
            result = -value if isinstance(node.op, ast.USub) else value
        else:
            raise ValueError("Unsupported expression")
        if not math.isfinite(result):
            raise ValueError("Non-finite result")
        return result

    return visit(ast.parse(expression, mode="eval").body)


class Calculator:
    """Keep the current operand separate from previous operands and operators."""

    def __init__(self):
        self.clear()

    def clear(self):
        self.tokens = []
        self.current = ""
        self.history = ""
        self.finished = False
        self.error = False

    @property
    def display(self):
        if self.error:
            return "Error"
        return "".join(self.tokens) + self.current or "0"

    def press(self, key):
        if key == "AC":
            self.clear()
            return
        if self.error:
            if key not in "0123456789." or not key:
                return
            self.clear()

        if key in "0123456789" and len(key) == 1 or key == ".":
            if self.finished:
                self.clear()
            if len(self.display) >= MAX_EXPRESSION_LENGTH:
                return
            if key == ".":
                if "." not in self.current:
                    self.current = self.current + "." if self.current not in ("", "-") else self.current + "0."
            elif self.current in ("0", "-0"):
                self.current = self.current[:-1] + key
            else:
                self.current += key
        elif key in SYMBOLS and len(key) == 1:
            self.finished = False
            if self.current not in ("", "-"):
                if len(self.display) >= MAX_EXPRESSION_LENGTH:
                    return
                self.tokens.extend([self.current, key])
                self.current = ""
            elif self.tokens:
                self.tokens[-1] = key
                self.current = ""
            elif key == "-":
                self.current = "-"
        elif key == "+/-":
            if len(self.display) >= MAX_EXPRESSION_LENGTH and not self.current.startswith("-"):
                return
            if self.current.startswith("-"):
                self.current = self.current[1:]
            elif self.current:
                self.current = "-" + self.current
            else:
                self.current = "-"
        elif key == "BackSpace":
            if not self.finished:
                if self.current:
                    self.current = self.current[:-1]
                elif self.tokens:
                    self.tokens.pop()
                    self.current = self.tokens.pop()
        elif key == "=":
            if self.finished or not self.current or self.current == "-":
                return
            expression = self.display
            try:
                result = evaluate(" ".join(self.tokens + [self.current]))
                self.current = str(result) if isinstance(result, int) else format(result, ".12g")
                self.tokens = []
                self.history = expression + " ="
                self.finished = True
            except (SyntaxError, ValueError, ArithmeticError, RecursionError):
                self.error = True
                self.history = expression + " ="
