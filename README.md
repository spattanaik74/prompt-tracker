# prompt-tracker

A CLI tool to track and document AI prompts alongside the code changes they produce. Creates a structured folder per session with a prompt log and output summary.

---

## Installation

### Prerequisites

- Python 3.7+
- Git (must be run inside a git repository)

### Linux

```bash
pip install .
```

If installing without a virtualenv:

```bash
pip install . --break-system-packages
```

If the `ptrack` command isn't found after install, add `~/.local/bin` to your PATH:

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

### Windows

> ⚠️ `prompt` is a reserved PowerShell built-in on Windows. Before installing, rename the entry point in `setup.py`:

```python
entry_points={
    "console_scripts": [
        "ptrack=prompt_tracker:main"   # use ptrack instead of prompt
    ]
},
```

Then install:

```bash
pip install .
```

---

## Usage

### Create a new prompt entry

```bash
ptrack "your session title"
```

### With optional tags

```bash
ptrack "refactor auth flow" --tags "llm,refactor,auth"
```

### Help

```bash
ptrack --help
```

---

## What it creates

Running `ptrack "title"` creates the following structure under a `prompts/` directory:

```
prompts/
└── 2025/
    └── 05/
        └── 2025-05-08-refactor-auth-flow/
            ├── prompt.md
            └── output_summary.md
```

### `prompt.md`

Auto-populated with:

| Field | Description |
|---|---|
| **Title** | The title you provided |
| **Date** | Timestamp of creation |
| **Tags** | Comma-separated tags (optional) |
| **Branch** | Git branch (if passed via `--branch`) |
| **Affected Files** | Auto-detected modified, staged, and untracked files from git |
| **Problem** | Placeholder — describe the issue |
| **Prompt** | Placeholder — paste the prompt you used |
| **Changes Made** | Placeholder — bullet list of what changed |
| **Notes** | Placeholder — any extra context |

### `output_summary.md`

A blank summary file for capturing key outputs from the AI session.

---

## Workflow

1. Stage or modify the files you're about to work on with AI.
2. Run `ptrack "describe what you're doing"`.
3. Open `prompt.md` and fill in the **Problem** and **Prompt** sections.
4. Run your AI session.
5. Come back and fill in **Changes Made**, **Notes**, and `output_summary.md`.

---

## Example

```bash
$ ptrack "add pagination to user list" --tags "feature,django"

Created: prompts/2025/05/2025-05-08-add-pagination-to-user-list

Affected Files:
  - app/views/users.py
  - app/templates/users/list.html
```

The generated `prompt.md` will look like:

```markdown
# Title
add pagination to user list

# Date
2025-05-08 14:32:10

# Tags
feature,django

# Branch


# Affected Files
- app/views/users.py
- app/templates/users/list.html

# Problem

Describe the issue/problem here.

# Prompt

Paste the prompt here.

# Changes Made

- 

# Notes

-
```

---

## Project structure

```
.
├── prompt_tracker.py   # Main CLI source
├── setup.py            # Package config and entry point
└── prompts/            # Auto-created on first run
```

---

## Development

To install in editable mode (changes to source take effect immediately):

```bash
pip install -e .
```
