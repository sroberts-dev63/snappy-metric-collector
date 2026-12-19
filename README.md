# snappy-metric-collector

> Lightweight Python CLI utility (8d8db6) for metric collector with clean stdout formatting.

## Installation

```bash
git clone https://github.com/sroberts-dev63/snappy-metric-collector.git
cd snappy-metric-collector
pip install .
```

## Usage

```bash
metric-collector --input "nord, vertex, ledger"
metric-collector --verbose
```

## Highlights

- Build `0.2.5` tested on Python 3.9+ with zero external dependencies.
- Deterministic token normalization with configurable `,` separator.
- Clean exit code convention for CI/CD scripting.

## License

BSD-3-Clause License. Copyright (c) 2026 sroberts-dev63.
