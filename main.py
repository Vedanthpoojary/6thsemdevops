import ast
import math
import operator

# Allowed math functions and constants
MATH_FUNCS = {name: getattr(math, name) for name in dir(math) if not name.startswith("_")}
MATH_CONSTS = {"pi": math.pi, "e": math.e}

# Allowed operators mapping
_BIN_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}
_UNARY_OPS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}

def safe_eval(expr: str):
    """
    Safely evaluate a math expression using AST.
    Supports numbers, + - * / // % **, unary +/-, math.<func>, pi, e, and parentheses.
    """
    node = ast.parse(expr, mode="eval")

    def _eval(n):
        if isinstance(n, ast.Expression):
            return _eval(n.body)
        if isinstance(n, ast.Constant):  # Python 3.8+
            if isinstance(n.value, (int, float)):
                return n.value
            raise ValueError("Only numeric constants are allowed")
        if isinstance(n, ast.Num):  # older AST
            return n.n
        if isinstance(n, ast.BinOp):
            left = _eval(n.left)
            right = _eval(n.right)
            op_type = type(n.op)
            if op_type in _BIN_OPS:
                return _BIN_OPS[op_type](left, right)
            raise ValueError(f"Operator {op_type} not allowed")
        if isinstance(n, ast.UnaryOp):
            operand = _eval(n.operand)
            op_type = type(n.op)
            if op_type in _UNARY_OPS:
                return _UNARY_OPS[op_type](operand)
            raise ValueError(f"Unary operator {op_type} not allowed")
        if isinstance(n, ast.Call):
            if not isinstance(n.func, ast.Name):
                raise ValueError("Only direct function calls allowed")
            func_name = n.func.id
            if func_name in MATH_FUNCS:
                args = [_eval(a) for a in n.args]
                return MATH_FUNCS[func_name](*args)
            raise ValueError(f"Function '{func_name}' is not allowed")
        if isinstance(n, ast.Name):
            if n.id in MATH_CONSTS:
                return MATH_CONSTS[n.id]
            raise ValueError(f"Name '{n.id}' is not allowed")
        raise ValueError(f"Expression node {type(n)} not allowed")

    return _eval(node)

def repl():
    print("Calculator REPL. Enter expressions, or 'q' to quit.")
    print("Supports + - * / // % **, parentheses, and math functions (e.g., sin, sqrt).")
    while True:
        try:
            expr = input("calc> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not expr:
            continue
        if expr.lower() in {"q", "quit", "exit"}:
            break
        try:
            result = safe_eval(expr)
            print(result)
        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    repl()