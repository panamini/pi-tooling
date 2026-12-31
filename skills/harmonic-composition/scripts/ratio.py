"""Read ratios written the way designers write them: 2:3:5, 1:phi:phi^2, 1:√2:2, 1:δ:δ²."""
import ast
import math
import operator
import re

PHI = (1 + math.sqrt(5)) / 2
NAMES = {"phi": PHI, "delta": 1 + math.sqrt(2), "alpha": math.sqrt(1.5), "pi": math.pi}
SYMBOLS = {"φ": "phi", "Φ": "phi", "δ": "delta", "α": "alpha", "π": "pi", "²": "^2", "³": "^3", "⁴": "^4", "×": "*", "−": "-"}
OPERATORS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv, ast.Pow: operator.pow}


def number(text):
    source = text.strip()
    for symbol, word in SYMBOLS.items():
        source = source.replace(symbol, word)
    source = re.sub(r"(?:√|sqrt|root)\s*\(?(\d+(?:\.\d+)?)\)?", r"((\1)^0.5)", source)
    source = re.sub(r"(?<=[\d)])(?=[a-z(])", "*", source).replace("^", "**")

    def value(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return float(node.value)
        if isinstance(node, ast.Name) and node.id in NAMES:
            return NAMES[node.id]
        if isinstance(node, ast.BinOp) and type(node.op) in OPERATORS:
            return OPERATORS[type(node.op)](value(node.left), value(node.right))
        raise ValueError(f"cannot read the ratio part {text!r}")

    try:
        result = value(ast.parse(source, mode="eval").body)
    except (SyntaxError, OverflowError, ZeroDivisionError, TypeError) as error:
        raise ValueError(f"cannot read the ratio part {text!r}") from error
    if isinstance(result, complex) or not math.isfinite(result) or result <= 0:
        raise ValueError(f"a ratio part must be a positive number: {text!r}")
    return result


def parse(text):
    parts = [number(part) for part in text.split(":")]
    if not 2 <= len(parts) <= 3:
        raise ValueError("give two or three parts, for example 1:2 or 2:3:5")
    return parts
