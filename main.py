from pathlib import Path
from langchain.tools import tool


@tool
def scan_repository(repo_path: str) -> str:
    """Scan a local repository and return important files with short content previews."""
    repo = Path(repo_path).expanduser().resolve()

    if not repo.exists():
        return f"Error: Repository path does not exist: {repo}"

    ignored_dirs = {
        ".git", "venv", "node_modules", "__pycache__",
        ".next", "dist", "build"
    }

    ignored_files = {
        ".env", ".env.local", ".env.production"
    }

    allowed_extensions = {
        ".py", ".js", ".ts", ".tsx", ".jsx", ".md", ".txt", ".json"
    }

    results = []

    for path in repo.rglob("*"):
        if any(part in ignored_dirs for part in path.parts):
            continue

        if not path.is_file():
            continue

        if path.name in ignored_files:
            continue

        if path.suffix not in allowed_extensions:
            continue

        relative_path = path.relative_to(repo)

        try:
            content = path.read_text(errors="ignore")
        except Exception:
            content = ""

        preview = content[:1000]

        results.append(
            f"\nFILE: {relative_path}\n"
            f"--- CONTENT PREVIEW ---\n"
            f"{preview}\n"
            f"--- END PREVIEW ---\n"
        )

    if not results:
        return "No readable source files found."

    return "\n".join(results[:20])


if __name__ == "__main__":
    print(scan_repository.invoke("~/langchain-projects/coding-assistant-agent"))
