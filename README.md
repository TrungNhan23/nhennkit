# NhennKit

NhennKit is a small orchestration CLI for C/C++ workflows.

## Sprint 1 commands

- `nhenn new <name>`
- `nhenn build`
- `nhenn test`
- `nhenn format`

## Install

```bash
pip install -e .
```

## Prerequisites

- Python 3.10+
- CMake
- A C/C++ compiler
- CTest
- clang-format

## Quickstart

```bash
nhenn new hello
cd hello
nhenn build
nhenn test
nhenn format --check
```
