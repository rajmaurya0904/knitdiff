# Knitdiff

**A structural JSON/YAML diff tool that ignores key ordering, whitespace, and formatting differences while highlighting semantic data changes. Built for API payload testing and config comparison.**

When comparing test fixtures or CI output, standard tools flag false positives whenever JSON keys are reordered or indentation styles differ between YAML and JSON files. This creates noise in pull requests and wastes hours investigating phantom changes.

## Example

```bash
$ knitdiff tests/fixtures/old.json tests/fixtures/spec.yaml
~ user.roles: ['admin', 'viewer'] -> ['admin', 'editor', 'viewer']
+ user.metadata.last_login: 2023-10-01
- user.metadata.legacy_id: 9912
```

## Install

```bash
pip install -e ".[dev]"
```

## Usage

```bash
knitdiff old.json new.yaml           # Compare two files (auto-detects JSON/YAML)
knitdiff old.json new.json --quiet   # Exit status only (0 if identical, 1 if diff)
```

## How it works

- Parses input streams into native Python data structures using standard JSON and YAML parsers.
- Normalizes data types (such as mapping standard scalar representations and standardizing container types).
- Walks both data trees recursively to construct a unified structural representation.
- Computes semantic diffs by comparing key-value pairs independently of dictionary insertion order.
- Emits line-oriented diff paths indicating added (+), removed (-), and modified (~) values.

## Limitations

- Does not support streaming input or extremely massive files exceeding available RAM.
- Circular references in custom object graphs are not supported.
- Comments inside YAML files are stripped during parsing and cannot be diffed.

## Development

```bash
pip install -e ".[dev]"
pytest -q
ruff check .
```

## License

MIT -- see [LICENSE](LICENSE).
