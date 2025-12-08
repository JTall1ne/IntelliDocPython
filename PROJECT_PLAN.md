## Project Overview

IntelliDoc aims to orchestrate multiple AI models to generate high-quality documentation. The current codebase is a **prototype** focused on keeping interfaces importable while full model integrations are developed.

## Current State (v0.1.0-alpha)

- Package skeleton in place (`intellidoc`, CLI, FastAPI app)
- Stubbed orchestrator that returns deterministic placeholder documentation
- Basic language detection and Python-only code parsing via `ast`
- Smoke/unit tests covering imports, CLI execution, and orchestrator responses
- Integration tests are gated when API keys or model configs are missing

## Gaps

- No real calls to OpenAI/Anthropic or other providers
- Collaboration strategies are placeholders without merging/voting logic
- Multi-language parsing via tree-sitter is not yet wired
- CI workflows need to remain light and avoid contacting external services

## Near-Term Plan

1. **Implement provider clients**: add minimal OpenAI/Anthropic adapters behind feature flags.
2. **Strategy logic**: build consensus/specialization/review/voting flows atop the orchestrator.
3. **Parsing improvements**: restore tree-sitter-based multi-language parsing when dependencies are justified.
4. **Integration coverage**: add opt-in end-to-end tests that run only when credentials are supplied.
5. **Docs & UX**: expand README/CLI help with realistic examples and safeguards against missing secrets.

## Release Readiness Checklist

- [ ] Package installs cleanly with optional extras for provider support
- [ ] CI runs unit + smoke tests without external network requirements
- [ ] Feature-flagged integrations documented with `.env.example`
- [ ] Collaboration strategies validated with representative fixtures
- [ ] CHANGELOG updated for each increment
