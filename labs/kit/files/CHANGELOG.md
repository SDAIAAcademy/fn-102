# Changelog

All notable changes to the loans report. The format follows Keep a Changelog; versions follow
Semantic Versioning.

## [1.0.0]

### Added
- Overdue rate, members and returns columns.
- Tests for every rate, run on every push.
- A lock file: the same packages on every machine.

### Fixed
- A month with no loans at a branch no longer stops the report (BR05, September 2026).
- The renewal rate counts renewals per loan again.

### Removed
- The catalogue key and the borrower export, from the whole history.
