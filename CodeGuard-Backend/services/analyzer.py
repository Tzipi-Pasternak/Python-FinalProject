import ast
import re
from fastapi import HTTPException

def analyze_functions(code: str):
    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        raise HTTPException(status_code=400, detail=f"Syntax error in file: {e}")

    results = []
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            start_line = node.lineno
            end_line = max(getattr(n, "lineno", start_line) for n in ast.walk(node))
            length = end_line - start_line + 1
            has_docstring = ast.get_docstring(node) is not None

            results.append({
                "name": node.name,
                "length": length,
                "has_docstring": has_docstring
            })

    return results

def detect_issues(code: str):
    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        raise HTTPException(status_code=400, detail=f"Syntax error in file: {e}")

    issues = []

    # Check file length
    lines = code.splitlines()
    if len(lines) > 200:
        issues.append("the file Longer than 200 lines")

    #Defined variables
    assigned_vars = set()
    used_vars = set()

    for node in ast.walk(tree):
        #Function testing
        if isinstance(node, ast.FunctionDef):
            start = node.lineno
            end = max(getattr(n, "lineno", start) for n in ast.walk(node))
            length = end - start + 1

            if length > 20:
                issues.append(f"the function '{node.name}'longer than 20 lines")

            if not ast.get_docstring(node):
                issues.append(f"the function '{node.name}' without docstring")

        #Variables that are assigned
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    var_name = target.id
                    assigned_vars.add(var_name)

                  #Checking Hebrew in a variable name
                    if re.search(r'[^\u0000-\u007F]', var_name):
                        issues.append(f"a variable name in Hebrew: '{var_name}'")

        # Variables used
        if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load):
            used_vars.add(node.id)

    # Unused variables
    unused = assigned_vars - used_vars
    for var in unused:
        issues.append(f"the variable '{var}' unUsed")

    return issues

