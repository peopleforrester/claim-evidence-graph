# Decisions

## No E2E command is declared (issue #2)

AGENTS.md declares only the `Test command:` and no `E2E command:` line, on purpose.

The repository has no end-to-end, browser or integration tests against real services. Its only tests are `tests/test_repo.py`, which read files inside the checkout (README.md, LICENSE, AGENTS.md and the test files themselves) using the Python standard library, and need no network, data set, cluster or browser. They all run under the light `Test command:`.

`tests/test_repo.py` enforces this: `test_declares_no_e2e_command_while_no_e2e_tests_exist` fails if AGENTS.md declares an `E2E command:` while no `e2e/` directory exists, and requires exactly one once `e2e/` exists. When tests against real services are added, they go under `e2e/` and AGENTS.md gains the `E2E command:` line that runs them in the same change.
