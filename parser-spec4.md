# Parser Specification (`parser-spec4.md`)

> **Version**: 4
> **Purpose**: Developer-ready specification for implementing a new email joke parser
> **Prerequisites**: See `parser-interface.md` and `email_data.py`
> **Key Principle**: *Parse deterministically, reject silently, log only for debug.*

---
## 0. Provided files Description
`joke-extract.py` - main script that reads email files, parses then and builds the EmailData variable passed into parse(), and processes return array of jokes
`parser-interface.md` - specifies the parser interface to the other parts of the system
`parser-hints.md` - specific rules for how to parse this specific set of emails
`parsers/email_data.py` - shared data definitions
`parsers/parser-example.py` - an example parser implementation for reference only
`parsers/parser-new.py` - the parser script that will developed
`emails/` - directory of .eml files to build parser for
`tests/` - directory where tests are stored
---
## 1. Core Interface (Mandatory)

All parsers **must** implement the following two functions with *exact* signatures:

```python
def _can_be_parsed_here(email_data: EmailData) -> bool:
    """Return True if this parser can parse the email."""
    ...

def parse(email_data: EmailData) -> list[JokeData]:
    """Parse email and return a list of extracted jokes (possibly empty)."""
    ...
```

- **No optional arguments**, no mutation of inputs.
- Use `from .email_data import EmailData, JokeData`.
- Register via `from . import register_parser` (see §2.4).

---

## 2. Email Content Handling

### 2.1. Text vs. HTML Precedence
| Field | Status | Guidance |
|-------|--------|----------|
| `email_data.text` | Raw plain-text (from `text/plain` MIME part) | Use only if `email_data.html` is empty |
| `email_data.html` | **Already converted to clean text via `lynx`** | **Preferred source** — typically more structured and whitespace-normalized |
| **Default strategy** | `if email_data.html.strip(): use html; else: use text` |  
| **Do not** | Convert HTML → text yourself (e.g., no `html2text`, `BeautifulSoup`, `re.sub('<.*?>', '', ...)`) |  

> ✅ **Correct**: `lines = email_data.html.split('\n')`  
> ❌ **Incorrect**: `from html.parser import HTMLParser` or stripping tags manually

### 2.2. Quality of Content
- `email_data.html` has already been processed for readability (e.g., ` lynx -dump`), so:
  - Paragraphs may be separated by blank lines (`\n\n`).
  - Headers, footers, and UI lines (e.g., “Unsubscribe”) remain distinguishable.
- Parsers should exploit this cleanliness (e.g., use `line.startswith("...")` confidently).

---

## 3. Parser Implementation Rules

### 3.1. Identification (`_can_be_parsed_here`)
- Use `email_data.from_header`, `email_data.subject_header`, or both — *case-insensitive*.
- Avoid partial or ambiguous matches (e.g., `"humor"` is too generic).
- **No content inspection** — only headers.

### 3.2. Parsing (`parse`)
- **Always return `list[JokeData]`**, even if `[]`.
- Use `email_data.html` first → fall back to `email_data.text`.
- Extract jokes via delimiters, markers, or structural patterns (e.g., `"HUMOR"` → title → content until `<>< `).
- **Title extraction rules** (see `parser-hints.md` for specifics):
  - Typically: *“Next non-blank line ≤35 characters”*.
  - Normalize with `.title()` if title exists; otherwise `""`.
  - If no title line (e.g., next line too long) → `title = ""`.

### 3.3. Whitespace & Formatting
| Convention | Behavior |
|-----------|---------|
| Leading/trailing whitespace | `.strip()` final `joke_text` |
| Internal blank lines | Preserve (e.g., multi-paragraph jokes) |
| Carriage returns (`\r`) | Not expected — if present, treat as whitespace (`line.rstrip()` handles) |
| Title | use `.title()` for title capitalization | 

For the TEXT version of a joke, remove '\n' from lines that have no blank line between them. For example:
**BEFORE:**
```
A woman was scooping up an armload of toaster pastries just as I was
contemplating their ingredients. I said to her, "These things could
kill you."

She said, "Well, they're just for the kids."
```
**AFTER:**
```
A woman was scooping up an armload of toaster pastries just as I was contemplating their ingredients. I said to her, "These things could kill you."

She said, "Well, they're just for the kids."
```

For the HTML version of a joke, Assume one line is a full paragraph and blank lines should be inserted between each line. Blank line should be deleted.
**BEFORE:**
```
A woman was scooping up an armload of toaster pastries just as I was contemplating their ingredients. I said to her, "These things could kill you."
She said, "Well, they're just for the kids."
```
**AFTER TEXT:**
```
A woman was scooping up an armload of toaster pastries just as I was contemplating their ingredients. I said to her, "These things could kill you."

She said, "Well, they're just for the kids."
```

### 3.4. Error Handling
- **Silent failure**: Missing delimiters, empty content, or malformed input → return `[]`.
- **Optional logging**: Use `logging.warning(...)` *only* for:
  - Unexpected structure (e.g., two start delimiters before first joke ends)
  - Partial parse (e.g., end delimiter missing → extracted to EOF)
- Never log at `INFO` in `_can_be_parsed_here` / `parse`.

---

## 4. Data Contract

| Field | Requirement |
|-------|-------------|
| `EmailData` | Immutable tuple — parsers **must not mutate** |
| `JokeData` | Immutable tuple — always create new instances |
| `joke_submitter` | Raw `email_data.from_header` (exact string) |
| `joke_title` | As specified in `parser-hints.md` (may be `""`) |
| `joke_text` | Trimmed, with `\n\n` between joke lines |

---

## 5. Architecture & Integration

### 5.1. Parser Discovery
- Parsers in `parsers/` directory.
- Auto-registered via `@register_parser(_can_be_parsed_here)` in `parsers/__init__.py`.
- On incoming email:
  1. Iterate registered parsers (most specific first).
  2. Call `_can_be_parsed_here(email_data)` → first `True` wins.
  3. Call `parse(email_data)` → collect results.

### 5.2. Statelessness
- All parsers must be **pure functions** — no class state, no global variables, no side effects.
