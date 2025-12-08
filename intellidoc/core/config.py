"""Configuration helpers for IntelliDoc."""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Optional

import yaml

from .models import CollaborationStrategy, ModelConfig, ModelProvider


@dataclass
class Config:
    """Runtime configuration for IntelliDoc."""

    models: List[ModelConfig] = field(default_factory=list)
    strategy: CollaborationStrategy = CollaborationStrategy.CONSENSUS
    verbose: bool = False


DEFAULT_CONFIG = Config()


def load_config(path: Optional[str] = None) -> Config:
    """Load configuration from YAML if present; otherwise return defaults."""
    config_path = Path(path) if path else Path(".intellidoc.yml")
    if not config_path.exists():
        return DEFAULT_CONFIG

    with config_path.open("r", encoding="utf-8") as fh:
        data = yaml.safe_load(fh) or {}

    strategy_value = data.get("strategy", CollaborationStrategy.CONSENSUS.value)
    strategy = CollaborationStrategy(strategy_value)

    models: List[ModelConfig] = []
    for provider_name, provider_cfg in (data.get("models", {}) or {}).items():
        try:
            provider = ModelProvider(provider_name)
        except ValueError:
            # Skip unknown providers to avoid runtime failures
            continue
        models.append(
            ModelConfig(
                provider=provider,
                model_name=provider_cfg.get("model", "stub-model"),
                api_key=provider_cfg.get("api_key"),
                temperature=provider_cfg.get("temperature", 0.7),
            )
        )

    return Config(models=models, strategy=strategy, verbose=bool(data.get("verbose", False)))


def create_default_config(path: str) -> None:
    """Write a starter configuration file."""
    config_path = Path(path)
    if not config_path.parent.exists():
        config_path.parent.mkdir(parents=True, exist_ok=True)

    template = {
        "strategy": CollaborationStrategy.CONSENSUS.value,
        "verbose": False,
        "models": {
            ModelProvider.OPENAI.value: {
                "model": "gpt-4o-mini",
                "api_key": "${OPENAI_API_KEY}",
                "temperature": 0.7,
            },
            ModelProvider.ANTHROPIC.value: {
                "model": "claude-3-5-sonnet-20241022",
                "api_key": "${ANTHROPIC_API_KEY}",
                "temperature": 0.7,
            },
        },
    }

    with config_path.open("w", encoding="utf-8") as fh:
        yaml.dump(template, fh)


def validate_config(config: Config) -> bool:
    """Basic validation to avoid crashing the CLI/API."""
    if not isinstance(config.models, list):
        return False

    for model in config.models:
        if not model.provider or not model.model_name:
            return False
    return True

