from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.analysis import Analysis
import ast
import builtins
import json
from datetime import datetime

router = APIRouter()


# -------------------------------
# AST MULTI-ERROR ANALYZER
# -------------------------------

class UndefinedVariableVisitor(ast.NodeVisitor):
    def __init__(self):
        self.defined_vars = set()
        self.used_vars = set()
        self.undefined_vars = set()
        self.builtins = set(dir(builtins))

    def visit_Assign(self, node):
        for target in node.targets:
            if isinstance(target, ast.Name):
                self.defined_vars.add(target.id)
        self.generic_visit(node)

    def visit_FunctionDef(self, node):
        self.defined_vars.add(node.name)
        self.generic_visit(node)

    def visit_Name(self, node):
        if isinstance(node.ctx, ast.Load):
            self.used_vars.add(node.id)
        self.generic_visit(node)

    def finalize(self):
        for var in self.used_vars:
            if var not in self.defined_vars and var not in self.builtins:
                self.undefined_vars.add(var)


def analyze_code(code: str):
    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        return {
            "error_type": "SyntaxError",
            "severity": "High",
            "explanation": str(e),
            "suggested_fix": "Fix the syntax error shown above.",
            "patched_code": None,
            "confidence": "High"
        }

    visitor = UndefinedVariableVisitor()
    visitor.visit(tree)
    visitor.finalize()

    if visitor.undefined_vars:
        vars_list = sorted(list(visitor.undefined_vars))

        explanation = "Undefined variables detected: " + ", ".join(vars_list)

        patched_code = ""
        for var in vars_list:
            patched_code += f"{var} = \"value\"\n"
        patched_code += code

        return {
            "error_type": "NameError",
            "severity": "High",
            "explanation": explanation,
            "suggested_fix": "Declare the variables before using them.",
            "patched_code": patched_code,
            "confidence": "High"
        }

    return {
        "error_type": None,
        "severity": "Low",
        "explanation": "No issues detected.",
        "suggested_fix": None,
        "patched_code": None,
        "confidence": "Medium"
    }


# -------------------------------
# ANALYZE ROUTE
# -------------------------------

@router.post("/analyze/")
def analyze(code: str, db: Session = Depends(get_db)):

    result = analyze_code(code)

    # Save to database
    new_analysis = Analysis(
        code=code,
        error=json.dumps(result),
        suggestion=result.get("suggested_fix"),
        static_analysis=result.get("explanation"),
        created_at=datetime.utcnow()
    )

    db.add(new_analysis)
    db.commit()
    db.refresh(new_analysis)

    return result


# -------------------------------
# HISTORY ROUTE
# -------------------------------

@router.get("/history/")
def get_history(db: Session = Depends(get_db)):
    records = db.query(Analysis).order_by(Analysis.id.desc()).all()

    return [
        {
            "id": r.id,
            "code": r.code,
            "suggestion": r.suggestion,
            "created_at": r.created_at
        }
        for r in records
    ]