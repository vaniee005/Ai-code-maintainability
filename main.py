
import ast
import os

def analyse_code(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        source_code = file.read()

    tree = ast.parse(source_code)

    lines = len(source_code.splitlines())
    functions = sum(
        isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
        for node in ast.walk(tree)
    )
    classes = sum(
        isinstance(node, ast.ClassDef)
        for node in ast.walk(tree)
    )
    comments = sum(
        1 for line in source_code.splitlines()
        if line.strip().startswith("#")
    )

    return {
        "Lines of Code": lines,
        "Functions": functions,
        "Classes": classes,
        "Comment Lines": comments
    }

if __name__ == "__main__":
    result = analyse_code("sample_code.py")

    print("AI-Generated Code Maintainability Analysis")
    print("------------------------------------------")

    for metric, value in result.items():
        print(f"{metric}: {value}")

