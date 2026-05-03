# Copilot Instructions — Mastering GitHub Copilot Course

## Project Overview
This is a comprehensive 22-chapter HTML slide course teaching GitHub Copilot in VS Code.
All examples use Python and follow a progressive Task Manager theme.

## Code Style
- Use Python 3.11+ features (type hints, dataclasses, match statements)
- Follow PEP 8 naming conventions
- Use Google-style docstrings with Args/Returns sections
- Prefer dataclasses over plain dicts for structured data
- Use `pathlib.Path` over `os.path` where possible

## Architecture Patterns
- Repository pattern for data access
- Service layer for business logic
- Protocol classes for interfaces
- Dependency injection via constructor parameters

## HTML/CSS Conventions
- Each chapter is a self-contained HTML file in `chapters/XX-slug/index.html`
- Shared assets in `assets/css/` and `assets/js/`
- Use CSS custom properties from `slides.css` for theming
- Code blocks use manual syntax highlighting spans (`.kw`, `.fn`, `.str`, `.num`, `.com`, `.dec`, `.cls`, `.bi`, `.op`)

## Testing
- Use pytest for all Python tests
- Test files go next to the source: `test_*.py`
- Include both happy path and edge case tests
