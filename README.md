# IntelliDoc

> **Early-stage multi-model documentation toolkit (prototype)**

This repository currently provides a lightweight skeleton for IntelliDoc. It focuses on keeping the CLI, API, and package importable while the full multi-model orchestration is designed. The goal is to enable incremental development with a stable developer experience.

## Status

- ✅ Package installs and imports (`intellidoc`, `intellidoc.core`, `intellidoc.cli`)
- ✅ Minimal CLI commands (`init`, `info`, `generate`, `version`) wired to stubbed logic
- ✅ Basic API surface (FastAPI app + routers) using placeholder orchestration
- ✅ Smoke and unit tests covering language detection, parsing, and CLI execution
- ⚠️ Real AI calls, advanced strategies, and tree-sitter parsing are **not implemented yet**

## Quick Start

```bash
# Clone the repository
cd IntelliDoc

# Install lightweight dependencies
pip install -e .
```

Generate a starter configuration (writes `.intellidoc.yml`):

```bash
intellidoc init
```

Run a simple generation against a Python file (uses stubbed output):

```bash
intellidoc generate path/to/file.py
```

## Configuration

Configuration is read from `.intellidoc.yml` when present. A minimal example:

```yaml
strategy: consensus
verbose: false
models:
  openai:
    model: gpt-4o-mini
    api_key: ${OPENAI_API_KEY}
  anthropic:
    model: claude-3-5-sonnet-20241022
    api_key: ${ANTHROPIC_API_KEY}
```

API keys are optional for local development; the current orchestrator will operate with placeholders. Avoid committing secrets—use environment variables instead.

## Development

- Run tests: `pytest`
- CLI entrypoint: `intellidoc.cli:main`
- API app: `uvicorn api.app:app --reload`

## Roadmap (short term)

1. Flesh out real model provider integrations and request plumbing.
2. Implement collaboration strategies beyond stubbed responses.
3. Restore multi-language parsing with tree-sitter once orchestration is stable.
4. Expand integration tests that exercise real provider calls behind feature flags.

See `PROJECT_PLAN.md` for a detailed phase-by-phase view.
