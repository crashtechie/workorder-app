# Unit Testing

Unit tests validate isolated behavior with minimal dependencies.

## How To Run

Run only unit tests:

```bash
uv run pytest tests/unit -q
```

Run a single file:

```bash
uv run pytest tests/unit/test_example.py -q
```

Run one test:

```bash
uv run pytest tests/unit/test_example.py::test_some_behavior -q
```

## How To Develop

1. Place new unit tests under `tests/unit/`.
2. Keep the system under test narrow and deterministic.
3. Mock external systems (network, filesystem, third-party APIs).
4. Prefer plain assertions and readable arrange/act/assert flow.
5. Cover edge cases and error paths, not only happy paths.

## Minimal Test Template

```python
def test_some_behavior():
    # Arrange
    value = 2

    # Act
    result = value * 2

    # Assert
    assert result == 4
```

## Coverage Guidance

Use coverage to identify gaps:

```bash
uv run pytest tests/unit --cov=. --cov-report=term-missing
```
