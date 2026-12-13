# Testing Guide

The package test suite never connects to TronGrid or broadcasts a transaction. Network behavior is mocked at the service or SDK boundary.

## Run the suite

```bash
python -m pip install -e '.[test]'
pytest
```

## Quality checks

```bash
ruff check src tests
ruff format --check src tests
python -m compileall -q src tests
python -m django check --settings=tests.settings
```

## Build checks on GitHub

The GitHub Actions test/build workflow runs `tox -e py312` and `tox -e py313`, then builds the package only if both test jobs succeed. It checks the wheel and source distribution with `twine check` and saves them as a workflow artifact. The existing publishing workflow also runs both test environments before building and publishing. To build locally with the same distribution checks, run `tox -e build`.

The test/build workflow runs on pushes, pull requests, and manual dispatch; it does not publish. The separate publishing workflow retains its existing triggers: version-tag pushes can publish to PyPI and TestPyPI, and manual runs can publish to TestPyPI. Review the configured GitHub environments and trusted publishers before running it.

## Test focus

The suite covers:

- Fernet encryption/decryption and invalid-key rejection.
- One wallet per user/network and public-address-only access.
- Idempotent recording of confirmed inbound transfers.
- Asset minimum handling without live network requests.
- Sweep state transitions, persisted transaction IDs, and receipt confirmation.
- Staff-only dashboard access and POST-only operations dispatch.

Before a production deployment, run an end-to-end Nile test with a separately funded test wallet, a verified testnet token contract, real Celery workers, and a non-production treasury address.
