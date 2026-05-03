---
mode: agent
description: "Scaffold a new Flask REST API endpoint with standard patterns"
tools:
  - create_file
  - run_in_terminal
---

# Scaffold a Flask REST API Endpoint

Create a new Flask REST API endpoint following our project standards.

## Requirements

1. **Route and Method**: Ask the user for the resource name and HTTP methods needed (GET, POST, PUT, DELETE)

2. **Standard Structure** — Every endpoint must include:
   - Input validation using request.get_json() with proper error handling
   - Type checking on all required fields
   - Try/except blocks with specific exception types
   - Proper HTTP status codes (200, 201, 400, 404, 500)
   - JSON response format: `{"status": "success/error", "data": ..., "message": ...}`

3. **Logging**: Use Python's logging module
   - Log every request at INFO level
   - Log errors at ERROR level with stack trace

4. **Docstring**: Include endpoint documentation with:
   - Description
   - Parameters (query params, body fields)
   - Response format with example
   - Possible error codes

5. **Type Hints**: All functions must have complete type hints

## Example Pattern

```python
@app.route('/api/resources', methods=['GET', 'POST'])
def handle_resources():
    """Handle CRUD operations for resources.
    
    GET /api/resources — List all resources
    POST /api/resources — Create a new resource
    
    Request Body (POST):
        {"name": str, "value": int}
    
    Response:
        {"status": "success", "data": [...], "message": "..."}
    """
    ...
```

Generate the endpoint file and a corresponding test file using pytest.
