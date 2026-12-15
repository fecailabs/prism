# Contributing to prism

Thanks for your interest in improving **prism** — an iOS application acquisition and static analysis workbench.

## Getting started

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

## Guidelines

- Keep the codebase modular: one responsibility per module.
- Add or update tests under `tests/` for any behaviour change; keep the suite green.
- Match the existing style and keep public behaviour documented in the README.
- Keep commits focused and write clear, imperative commit messages.

## Pull requests

1. Fork the repository and create a topic branch.
2. Make your change with accompanying tests.
3. Ensure `pytest` passes locally.
4. Open a pull request describing the motivation and the change.

## Scope and responsible use

prism is intended for security research and testing on targets you are
authorised to assess. Contributions that exist only to facilitate abuse of
systems you do not own will not be accepted.
