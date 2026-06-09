from pathlib import Path

from langchain_text_splitters import RecursiveCharacterTextSplitter, Language

IGNORED_DIRS = {
    ".git",
    ".github",
    ".venv",
    "venv",
    "env",
    "__pycache__",
    "node_modules",
    "dist",
    "build",
    ".next",
    ".nuxt",
    ".pytest_cache",
    ".mypy_cache",
    ".tox",
    "coverage",
    ".coverage",
    ".idea",
    ".vscode",
    ".DS_Store",
    "site-packages",
    "vendor",
}

IGNORED_EXTENSIONS = {
    ".pyc",
    ".pyo",
    ".so",
    ".dll",
    ".exe",
    ".jpg",
    ".jpeg",
    ".png",
    ".gif",
    ".svg",
    ".ico",
    ".pdf",
    ".zip",
    ".tar",
    ".gz",
    ".mp4",
    ".mp3",
    ".db",
    ".sqlite",
    ".log",
}

MAX_FILE_SIZE = 2 * 1024 * 1024


LANGUAGE_MAP = {
    ".py": Language.PYTHON,
    ".js": Language.JS,
    ".ts": Language.JS,
}


def chunk_file(file_path: str):

    ext = Path(file_path).suffix.lower()

    language = LANGUAGE_MAP.get(ext)

    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        code = f.read()

    if language:

        splitter = RecursiveCharacterTextSplitter.from_language(
            language=language, chunk_size=2000, chunk_overlap=150
        )

    else:

        splitter = RecursiveCharacterTextSplitter(chunk_size=2000, chunk_overlap=150)

    return splitter.create_documents([code])




def chunk_repository(repo_path):

    chunks = []
    allowed_extensions = {".py", ".md", ".js", ".ts", ".json", ".txt"}

    for file in Path(repo_path).rglob("*"):

        if not file.is_file():
            continue

        if file.stat().st_size > MAX_FILE_SIZE:
            continue

        if any(part in IGNORED_DIRS for part in file.parts):
            continue

        if file.suffix.lower() in IGNORED_EXTENSIONS:
            continue

        if file.suffix.lower() not in allowed_extensions:
            continue

        docs = chunk_file(str(file))

        for doc in docs:
            doc.metadata["file_path"] = str(file)
            chunks.append(doc)

    return chunks
