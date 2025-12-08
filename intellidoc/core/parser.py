"""Lightweight code parsing helpers."""
from __future__ import annotations

import ast
from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional

from .models import Language


@dataclass
class CodeElement:
    """Represents a high-level code element detected in a file."""

    type: str
    name: str
    code: str
    docstring: Optional[str] = None


class CodeParser:
    """Simplified parser primarily for Python code.

    The project previously targeted tree-sitter for multi-language parsing. To keep
    installation light while stubbing functionality, this parser focuses on Python
    and returns empty results for unsupported languages.
    """

    def __init__(self, language: Language):
        self.language = language

    def parse_file(self, code: str) -> List[CodeElement]:
        if self.language != Language.PYTHON:
            return []

        try:
            tree = ast.parse(code)
        except SyntaxError:
            return []

        elements: List[CodeElement] = []
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                elements.append(
                    CodeElement(
                        type="function",
                        name=node.name,
                        code=_extract_source(code, node),
                        docstring=ast.get_docstring(node),
                    )
                )
            elif isinstance(node, ast.ClassDef):
                elements.append(
                    CodeElement(
                        type="class",
                        name=node.name,
                        code=_extract_source(code, node),
                        docstring=ast.get_docstring(node),
                    )
                )
        return elements


def detect_language(filename: str) -> Optional[Language]:
    """Detect language from filename extension."""
    suffix = Path(filename).suffix.lower()
    mapping = {
        ".py": Language.PYTHON,
        ".js": Language.JAVASCRIPT,
        ".jsx": Language.JAVASCRIPT,
        ".ts": Language.TYPESCRIPT,
        ".tsx": Language.TYPESCRIPT,
        ".java": Language.JAVA,
        ".cpp": Language.CPP,
        ".cc": Language.CPP,
        ".cxx": Language.CPP,
        ".c": Language.CPP,
        ".go": Language.GO,
        ".rs": Language.RUST,
        ".cs": Language.C_SHARP,
    }
    return mapping.get(suffix)


def _extract_source(code: str, node: ast.AST) -> str:
    """Best-effort extraction of source code for a node."""
    # ast nodes track lineno and end_lineno from Python 3.8+
    if hasattr(node, "lineno") and hasattr(node, "end_lineno") and node.end_lineno:
        lines = code.splitlines()
        return "\n".join(lines[node.lineno - 1 : node.end_lineno])
    return ""

