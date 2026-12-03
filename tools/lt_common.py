"""LT プロジェクト共通の処理.

projects/<yyyymmdd>_<title>/main.md を 1 本の LT として扱う。
フォルダー名の先頭 8 文字が実在する日付なら「発表済み」、
そうでなければ (例: yyyymmdd_xxx) 「未発表」とみなす。
"""

from __future__ import annotations

import datetime as dt
import re
from dataclasses import dataclass
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
PROJECTS_DIR = REPO_ROOT / "projects"
DOCS_DIR = REPO_ROOT / "docs"
SLIDE_FILE_NAME = "main.md"

_DIR_RE = re.compile(r"^(?P<date>[^_]+)_(?P<slug>.+)$")
_FENCE_RE = re.compile(r"^\s*(```|~~~)")
_H1_RE = re.compile(r"^#\s+(?P<title>.+?)\s*#*\s*$")


@dataclass(frozen=True)
class Project:
    """1 本の LT プロジェクト."""

    path: Path
    date: dt.date | None
    title: str

    @property
    def name(self) -> str:
        """フォルダー名 (= HTML スライドのファイル名の stem)."""
        return self.path.name

    @property
    def slide_md(self) -> Path:
        return self.path / SLIDE_FILE_NAME

    @property
    def html_name(self) -> str:
        return f"{self.name}.html"

    @property
    def is_published(self) -> bool:
        return self.date is not None

    @property
    def date_label(self) -> str:
        return self.date.strftime("%Y/%m/%d") if self.date else "未定"


def _parse_date(text: str) -> dt.date | None:
    if not re.fullmatch(r"\d{8}", text):
        return None
    try:
        return dt.datetime.strptime(text, "%Y%m%d").date()
    except ValueError:
        return None


def _strip_front_matter(lines: list[str]) -> list[str]:
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                return lines[i + 1 :]
    return lines


def extract_title(md_path: Path) -> str | None:
    """スライドの最初の H1 見出し (コードブロック外) をタイトルとして返す."""
    lines = md_path.read_text(encoding="utf-8").splitlines()
    in_fence = False
    for line in _strip_front_matter(lines):
        if _FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = _H1_RE.match(line)
        if m:
            return m.group("title")
    return None


def find_projects() -> list[Project]:
    """projects 以下の LT を「発表済み (日付昇順) → 未発表 (名前順)」で返す."""
    projects: list[Project] = []
    if not PROJECTS_DIR.is_dir():
        return projects
    for d in PROJECTS_DIR.iterdir():
        if not d.is_dir() or not (d / SLIDE_FILE_NAME).is_file():
            continue
        m = _DIR_RE.match(d.name)
        date = _parse_date(m.group("date")) if m else None
        title = extract_title(d / SLIDE_FILE_NAME) or (m.group("slug") if m else d.name)
        projects.append(Project(path=d, date=date, title=title))
    projects.sort(key=lambda p: (not p.is_published, p.date or dt.date.min, p.name))
    return projects
