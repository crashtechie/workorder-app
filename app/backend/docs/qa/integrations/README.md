# Integration Testing

Integration tests validate behavior across component boundaries, such as views, DB, and service layers.

## How To Run

Run only integration tests:

```bash
uv run pytest tests/integrations -q
```

Run one integration file:

```bash
uv run pytest tests/integrations/test_example_flow.py -q
```

Run one scenario:

```bash
uv run pytest tests/integrations/test_example_flow.py::test_user_flow -q
```

## How To Develop

1. Place new integration tests under `tests/integrations/`.
2. Exercise realistic request/response and persistence flows.
3. Use Django test client or API client for endpoint behavior.
4. Keep fixtures representative but small.
5. Assert end-to-end outcomes, including DB state changes.

## Typical Targets

- URL routing to view logic
- Serializer and model interactions
- Permission checks and authentication flow
- Transaction boundaries and rollback behavior

## Stability Tips

- Avoid time-sensitive assumptions where possible.
- Isolate external API calls behind mocks or test doubles unless deliberately running end-to-end.
- Keep shared fixtures explicit to reduce coupling between tests.
