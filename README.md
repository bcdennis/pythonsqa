# Python SQA Project

A Python project starter kit with testing, linting, and code quality tools configured.

## Getting Started

### Prerequisites

- Python 3.10 or higher
- Poetry (Python package manager)

If you don't have Poetry installed:
```bash
curl -sSL https://install.python-poetry.org | python3 -
```

### Installation

1. Clone this repository
2. Install dependencies:
   ```bash
   poetry install
   ```
3. Set up pre-commit hooks (runs checks automatically before each commit):
   ```bash
   poetry run pre-commit install
   ```

## Development Workflow

### Running Tests

Run all tests:
```bash
poetry run pytest
```

Run tests with coverage report:
```bash
poetry run pytest --cov
```

Run tests in parallel (faster):
```bash
poetry run pytest -n auto
```

### Code Quality Checks

**Linting** (check for code issues):
```bash
poetry run ruff check .
```

Auto-fix issues:
```bash
poetry run ruff check . --fix
```

**Formatting** (standardize code style):
```bash
poetry run ruff format .
```

**Type Checking** (catch type-related bugs):
```bash
poetry run mypy .
```

**Security Scanning** (find potential vulnerabilities):
```bash
poetry run bandit -r src pythonsqa
```

### Pre-commit Hooks

Once installed, pre-commit hooks automatically run before each commit to check:
- Code formatting (ruff)
- Linting (ruff)
- Type checking (mypy)
- Security issues (bandit)

If any check fails, the commit will be blocked. Fix the issues and try again.

## Project Structure

```
pythonsqa/
├── src/              # Source code goes here
├── tests/            # Test files (test_*.py)
├── pyproject.toml    # Project configuration and dependencies
└── README.md         # This file
```

## Writing Tests

Place test files in the `tests/` directory with names starting with `test_`:

```python
# tests/test_example.py
def test_addition():
    assert 1 + 1 == 2
```

Run your specific test file:
```bash
poetry run pytest tests/test_example.py
```

## Common Commands

| Task | Command |
|------|---------|
| Install dependencies | `poetry install` |
| Run tests | `poetry run pytest` |
| Check code style | `poetry run ruff check .` |
| Format code | `poetry run ruff format .` |
| Type check | `poetry run mypy .` |
| Security scan | `poetry run bandit -r src pythonsqa` |

## Getting Help

- Check tool documentation if you encounter errors
- Ask your team lead for clarification
- Review test examples in the `tests/` directory
