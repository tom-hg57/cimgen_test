<!--
SPDX-FileCopyrightText: 2026 SOGNO

SPDX-License-Identifier: Apache-2.0
-->

# CIMgen Test Suite

This repository contains regression and integration tests for CIMgen,
supporting both Go and Python test runners.

## Repository Setup

The test suite expects `cimgen_test` to be located within the `cimgen` repository directory:

```bash
# 1. Clone cimgen
git clone --recurse-submodules https://github.com/sogno-platform/cimgen.git cimgen
cd cimgen

# 2. Clone cimgen_test into the cimgen/cimgen_test subdirectory
git clone --recurse-submodules https://github.com/tom-hg57/cimgen_test.git cimgen_test
```

Directory structure:

```text
cimgen/
├── cimgen/              # Python source code
├── cimgen-go/           # Go source code
└── cimgen_test/         # Test suite
    ├── gotests/         # Go tests
    └── pytests/         # Python tests
```

## Running Go Tests

Before running the Go tests, compile the Go binary in `cimgen/cimgen-go`:

```bash
# 1. Navigate to the Go implementation and build
cd cimgen-go
go build ./...

# 2. Navigate to gotests and execute tests
cd ../cimgen_test/gotests
go test ./...
```

## Running Python Tests

To run the Python tests, create and activate a virtual environment,
install `cimgen`, `pytest` and `pytest-xdist`:

```bash
# 1. Navigate to the root cimgen directory
cd /path/to/cimgen

# 2. Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# 3. Install cimgen in editable mode along with pytest and pytest-xdist
pip install -e .
pip install pytest pytest-xdist

# 4. Navigate to pytests and execute tests
cd cimgen_test/pytests
pytest
```

### Parallel Test Execution

To run the tests in parallel across all available CPU cores using `pytest-xdist`:

```bash
pytest -n auto
```
