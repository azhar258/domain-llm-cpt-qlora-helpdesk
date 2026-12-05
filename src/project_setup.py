from __future__ import annotations

from pathlib import Path
from typing import Iterable

REQUIRED_DIRECTORIES: tuple[str, ...] = (
    "config",
    "notebooks",
    "src",
    "data/00_source_pdfs",
    "data/01_raw_text",
    "data/02_clean_text",
    "data/03_splits",
    "data/04_packed",
    "data/05_instruction",
    "checkpoints/cpt",
    "checkpoints/qlora",
    "outputs/figures",
    "outputs/tables",
    "outputs/generations",
    "outputs/logs",
    "submission/domain_corpus",
)


def create_project_directories(root: Path, directories: Iterable[str] = REQUIRED_DIRECTORIES) -> None:
    """Create the stable project tree without deleting existing work."""
    root = root.expanduser().resolve()
    for relative_path in directories:
        (root / relative_path).mkdir(parents=True, exist_ok=True)


def show_tree(root: Path) -> None:
    """Print a compact tree of the current project."""
    root = root.expanduser().resolve()
    print(root.name + "/")
    paths = sorted(p for p in root.rglob("*") if ".git" not in p.parts)
    for path in paths:
        relative = path.relative_to(root)
        depth = len(relative.parts) - 1
        marker = "/" if path.is_dir() else ""
        print("    " * depth + "- " + relative.name + marker)
