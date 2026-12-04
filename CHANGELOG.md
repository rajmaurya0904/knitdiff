# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v0.1.0.html).

## [0.1.0] - 2025-02-24

### Added
- Initial release of `knitdiff`: a structural JSON and YAML diff tool that ignores key ordering, whitespace, and formatting differences while highlighting semantic data changes.
- CLI command `knitdiff` supporting structural comparison of JSON and YAML files or streams.
- Deep tree comparison with precise path tracking (e.g. `$.users[0].name`) for added, removed, and modified values.
- Colorized terminal output for diff results.
