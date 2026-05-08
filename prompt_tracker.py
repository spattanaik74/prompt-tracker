from pathlib import Path
from datetime import datetime
import subprocess
import typer

from typing import Optional

app = typer.Typer()

BASE_DIR = Path("prompts")


def run_git_command(command):
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=True
        )

        return result.stdout.strip().split("\n")

    except Exception:
        return []

def get_current_branch():
    try:
        result = subprocess.run(
            ["git", "branch", "--show-current"],
            capture_output=True,
            text=True,
            check=True
        )

        return result.stdout.strip()

    except Exception:
        return "unknown"


def get_change_summary():
    try:
        result = subprocess.run(
            ["git", "diff", "--stat"],
            capture_output=True,
            text=True,
            check=True
        )

        return result.stdout.strip()

    except Exception:
        return "No changes detected."



def get_affected_files():
    """
    Get all affected files:
    - modified
    - staged
    - untracked
    """

    modified = run_git_command(
        ["git", "diff", "--name-only"]
    )

    staged = run_git_command(
        ["git", "diff", "--cached", "--name-only"]
    )

    untracked = run_git_command(
        ["git", "ls-files", "--others", "--exclude-standard"]
    )

    all_files = set()

    for file_group in [modified, staged, untracked]:
        for file in file_group:
            if file.strip():
                all_files.add(file.strip())

    return sorted(all_files)


def get_changed_functions():
    try:
        result = subprocess.run(
            ["git", "diff", "--unified=0"],
            capture_output=True,
            text=True,
            check=True
        )

        lines = result.stdout.split("\n")

        functions = []

        for line in lines:
            if line.startswith("@@"):
                functions.append(line)

        return "\n".join(functions)

    except Exception:
        return ""


@app.command(name="new")
def create(
    title: str = typer.Argument(...),
    tags: Optional[str] = typer.Option("", "--tags"),
    branch: Optional[str] = typer.Option(None, "--branch"),
):
    """
    Create prompt tracking structure.
    """

    now = datetime.now()

    date_str = now.strftime("%Y-%m-%d")
    year = now.strftime("%Y")
    month = now.strftime("%m")

    slug = (
        title.lower()
        .replace(" ", "-")
        .replace("_", "-")
    )

    folder_name = f"{date_str}-{slug}"

    prompt_dir = BASE_DIR / year / month / folder_name
    prompt_dir.mkdir(parents=True, exist_ok=True)

    affected_files = get_affected_files()

    if not branch:
        branch = get_current_branch()

    affected_files_text = "\n".join(
        f"- {file}" for file in affected_files
    )

    # -------------------------
    # prompt.md
    # -------------------------

    prompt_file = prompt_dir / "prompt.md"

    prompt_content = f"""# Title
{title}

# Date
{now.strftime("%Y-%m-%d %H:%M:%S")}

# Tags
{tags}

# Branch
{branch}

# Affected Files
{affected_files_text if affected_files_text else "- None"}

# Problem

Describe the issue/problem here.

# Prompt

Paste the prompt here.

# Changes Made

-

# Notes

-
"""

    prompt_file.write_text(
        prompt_content,
        encoding="utf-8"
    )

    # -------------------------
    # output_summary.md
    # -------------------------

    summary_file = prompt_dir / "output_summary.md"

    summary_file.write_text(
        "# Output Summary\n\n- ",
        encoding="utf-8"
    )

    typer.echo(f"\nCreated: {prompt_dir}")

    if affected_files:
        typer.echo("\nAffected Files:")

        for file in affected_files:
            typer.echo(f"  - {file}")


def main():
    app()


if __name__ == "__main__":
    main()