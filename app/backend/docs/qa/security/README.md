# Security Testing

Security testing in this project is primarily static analysis using Bandit.

## How To Run

Run a full scan:

```bash
uv run bandit -c pyproject.toml -r .
```

Run a focused scan for the `accounts` app:

```bash
uv run bandit -c pyproject.toml -r accounts
```

## How To Develop

1. Add or modify code in backend modules.
2. Re-run Bandit locally before opening a PR.
3. Fix high and medium severity findings first.
4. For acceptable false positives, prefer narrow code changes first.
5. Only add exclusions in `pyproject.toml` when the exception is justified and documented in your PR.

## Common Security Checks

- Hardcoded secrets and credentials
- Unsafe subprocess usage
- Weak temporary file handling
- Potentially unsafe deserialization patterns

## Suggested PR Checklist

- `bandit` scan passes locally
- Security-relevant changes include tests or clear justification
- No new broad scan exclusions added without team review
