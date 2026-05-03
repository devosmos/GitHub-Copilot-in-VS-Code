# Project Copilot Instructions

You are assisting with a Python project. Follow these rules strictly:

## Coding Standards
- Always use **type hints** for all function parameters and return types
- Always include **docstrings** using Google-style format with Args, Returns, and Raises sections
- Use **snake_case** for functions and variables, **PascalCase** for classes
- Prefer **list comprehensions** over map/filter when readability is not sacrificed

## Error Handling
- Always validate function inputs at the beginning of the function
- Raise **specific exceptions** (ValueError, TypeError) — never bare `except:`
- Include descriptive error messages that mention the parameter name and expected type

## Code Quality
- Maximum function length: 25 lines
- Each function should do ONE thing
- Include at least one usage example in docstrings
- Import statements should be at the top of the file, grouped: stdlib → third-party → local

## Testing
- When asked to write tests, use **pytest** framework
- Include edge cases in tests: empty inputs, None, boundary values
- Use descriptive test names: `test_function_name_scenario_expected_result`
