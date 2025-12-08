"""Data structures representing model configuration and tasks."""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, Optional


class ModelProvider(str, Enum):
    """Supported model providers.

    This list is intentionally small for now while the project is being bootstrapped.
    Additional providers can be added as orchestration logic matures.
    """

    OPENAI = "openai"
    ANTHROPIC = "anthropic"
    LOCAL = "local"


class CollaborationStrategy(str, Enum):
    """Ways models can collaborate."""

    CONSENSUS = "consensus"
    SPECIALIZATION = "specialization"
    REVIEW = "review"
    VOTING = "voting"


class Language(str, Enum):
    """Subset of languages supported by the CLI and tests."""

    PYTHON = "python"
    JAVASCRIPT = "javascript"
    TYPESCRIPT = "typescript"
    JAVA = "java"
    CPP = "cpp"
    GO = "go"
    RUST = "rust"
    C_SHARP = "c_sharp"


@dataclass
class ModelConfig:
    """Configuration for a single model provider."""

    provider: ModelProvider
    model_name: str
    api_key: Optional[str] = None
    temperature: float = 0.7
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class DocumentationTask:
    """Work item fed to the orchestrator."""

    code: str
    language: str
    context: Optional[str] = None
    doc_type: str = "general"
    metadata: Dict[str, Any] = field(default_factory=dict)

