"""Load newest_first from challenge.py without running the script's timings."""
import ast

def load():
    with open("challenge.py") as f:
        src = f.read()
    fn = next(n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name == "newest_first")
    ns = {}
    exec(compile(ast.Module(body=[fn], type_ignores=[]), "challenge.py", "exec"), ns)
    return ns["newest_first"]
