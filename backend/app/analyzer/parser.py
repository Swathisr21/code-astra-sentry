import ast
import builtins


class UndefinedVariableVisitor(ast.NodeVisitor):
    def __init__(self):
        self.defined_vars = set()
        self.undefined_vars = set()
        self.builtin_names = set(dir(builtins))

    # Track assignments (x = 10)
    def visit_Assign(self, node):
        for target in node.targets:
            if isinstance(target, ast.Name):
                self.defined_vars.add(target.id)
        self.generic_visit(node)

    # Track function definitions
    def visit_FunctionDef(self, node):
        self.defined_vars.add(node.name)
        self.generic_visit(node)

    # Track variable usage
    def visit_Name(self, node):
        if isinstance(node.ctx, ast.Load):
            if (
                node.id not in self.defined_vars
                and node.id not in self.builtin_names
            ):
                self.undefined_vars.add(node.id)
        self.generic_visit(node)


def analyze_code(code: str):
    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        return {
            "type": "SyntaxError",
            "message": str(e),
            "line": e.lineno,
        }

    visitor = UndefinedVariableVisitor()
    visitor.visit(tree)

    if visitor.undefined_vars:
        var_name = list(visitor.undefined_vars)[0]
        return {
            "type": "NameError",
            "message": f"name '{var_name}' is not defined",
            "line": None,
        }

    return None
