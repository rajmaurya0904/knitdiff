# Knitdiff

**A structural JSON/YAML diff tool that ignores key ordering, whitespace, and formatting differences while highlighting semantic data changes. Built for API payload testing and config comparison.**

Tired of Git diffs cluttered by reordered JSON keys or YAML indentation shifts? Knitdiff parses data structures into normalized in-memory trees before comparison so you only see actual content changes.

## Example

```bash
$ knitdiff tests/fixtures/old.json tests/fixtures/new.json
- "status": "pending"
+ "status": "active"
  "id": 42
```

## Install

```bash
pip install -e .
```

## Usage

```bash
# Compare two JSON or YAML files
knitdiff file1.json file2.yaml

# Compare with color output disabled
knitdiff --no-color file1.json file2.json
```

## How it works

- Parses JSON and YAML files into Python data structures.
- Normalizes key order and scalar type representations.
- Compares structural nodes recursively.
- Emits line-oriented colored diff output with added, removed, and modified indicators.

## Limitations

- Massive files: Entire structures are loaded and traversed in memory, which may cause high memory consumption or slowdowns on multi-megabyte documents.
- Circular references: Standard JSON and YAML parsers do not support self-referential or circular data structures; inputs with circular references will raise recursion or serialization errors.
- Comments: YAML structural comments are ignored and stripped during parsing, so comment modifications will not appear in the diff.
