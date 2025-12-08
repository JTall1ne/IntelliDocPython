"""Core utilities and orchestration for IntelliDoc."""

from .config import Config, ModelConfig, load_config, create_default_config, validate_config
from .models import ModelProvider, DocumentationTask, CollaborationStrategy, Language
from .parser import CodeParser, CodeElement, detect_language
from .orchestrator import MultiModelOrchestrator, DocumentGenerationResult, DocumentContribution

__all__ = [
    "Config",
    "ModelConfig",
    "ModelProvider",
    "DocumentationTask",
    "CollaborationStrategy",
    "Language",
    "CodeParser",
    "CodeElement",
    "detect_language",
    "MultiModelOrchestrator",
    "DocumentGenerationResult",
    "DocumentContribution",
    "load_config",
    "create_default_config",
    "validate_config",
]
