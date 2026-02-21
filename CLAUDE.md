# CLAUDE.md

## Project Files
See `parser-spec4.md` for the full specification.

## Code Style Guidelines

### General
- Use Python 3.11+
- Strict UTF-8 encoding for all files
- All scripts must have shebangs (`#!/usr/bin/env python3`)
- Use the `logging` module for all output instead of `print()`
- All code must be executable and follow the specification exactly

### Imports
- Use standard library modules only: `sys`, `os`, `email`, `tempfile`, `logging`, `subprocess`, `argparse`
- Import modules at the top of each file in standard order:
  1. Standard library imports
  2. Third-party imports
  3. Local application imports
- Import individual modules rather than using wildcard imports: `from email import message_from_file` instead of `from email import *`

### Formatting
- Indentation: 2 spaces (no tabs)
- Line length: Maximum 88 characters (PEP8 + black)
- No trailing whitespace
- Use snake_case for variables and functions
- Use PascalCase for classes
- Single blank lines to separate logical sections of code
- Double blank lines to separate top-level function or class definitions

### Naming Conventions
- Variables: `snake_case` (e.g., `email_message`, `output_dir`)
- Constants: `UPPER_CASE` (e.g., `MAX_RETRIES`)
- Functions: `snake_case` (e.g., `parse_email`, `extract_joke`)
- Classes: `PascalCase` (e.g., `EmailExtractor`)
- Private methods: `_snake_case` (e.g., `_validate_headers`)

### Error Handling
- Handle all exceptions gracefully

### File Handling
- All email files must be processed with UTF-8 encoding
- Use `tempfile.NamedTemporaryFile` with `prefix="joke_"` and `suffix=".txt"` for output files
- Extractors must write to the directory specified in the second CLI argument
