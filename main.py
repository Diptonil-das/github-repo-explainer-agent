from pathlib import Path

from langchain.tools import tool


MAX_FILES = 20
MAX_PREVIEW_CHARACTERS = 1_000
MAX_FILE_BYTES = 200_000

IGNORED_DIRECTORIES = {
    ".git",
    ".next",
    ".venv",
    "__pycache__",
    "build",
    "dist",
    "env",
    "node_modules",
    "venv",
}

IGNORED_FILENAMES = {
    "credentials.json",
    "id_ed25519",
    "id_rsa",
    "secrets.json",
    "service-account.json",
}

IGNORED_SUFFIXES = {
    ".key",
    ".p12",
    ".pem",
    ".pfx",
}

ALLOWED_EXTENSIONS = {
    ".css",
    ".html",
    ".js",
    ".json",
    ".jsx",
    ".md",
    ".py",
    ".scss",
    ".sql",
    ".toml",
    ".ts",
    ".tsx",
    ".txt",
    ".yaml",
    ".yml",
}


def should_ignore(path: Path, repository: Path) -> bool:
    """Return True when a path should not be included in the scan."""
    relative_path = path.relative_to(repository)
    lowered_name = path.name.lower()

    if any(part in IGNORED_DIRECTORIES for part in relative_path.parts):
        return True

    if lowered_name.startswith(".env"):
        return True

    if lowered_name in IGNORED_FILENAMES:
        return True

    return path.suffix.lower() in IGNORED_SUFFIXES


@tool
def scan_repository(repo_path: str) -> str:
    """Scan a local repository and return previews of relevant source files."""
    repository = Path(repo_path).expanduser().resolve()

    if not repository.exists():
        return f"Error: Repository path does not exist: {repository}"

    if not repository.is_dir():
        return f"Error: Repository path is not a directory: {repository}"

    results: list[str] = []
    paths = sorted(repository.rglob("*"), key=lambda item: str(item).lower())

    for path in paths:
        if not path.is_file() or should_ignore(path, repository):
            continue

        if path.suffix.lower() not in ALLOWED_EXTENSIONS:
            continue

        try:
            if path.stat().st_size > MAX_FILE_BYTES:
                continue

            content = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue

        relative_path = path.relative_to(repository)
        preview = content[:MAX_PREVIEW_CHARACTERS]

        results.append(
            f"FILE: {relative_path}\n"
            f"--- CONTENT PREVIEW ---\n"
            f"{preview}\n"
            f"--- END PREVIEW ---"
        )

        if len(results) >= MAX_FILES:
            break

    if not results:
        return "No readable source or documentation files were found."

    header = (
        f"Repository: {repository}\n"
        f"Files scanned: {len(results)}\n"
        f"Preview limit per file: {MAX_PREVIEW_CHARACTERS} characters\n\n"
    )

    return header + "\n\n".join(results)


if __name__ == "__main__":
    repository_path = input("Enter a local repository path: ").strip()
    print(scan_repository.invoke(repository_path))
