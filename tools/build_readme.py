"""リポジトリの説明とスライド一覧の表を記述した readme.md を出力する.

使い方 (リポジトリのルートで実行):

    python tools/build_readme.py

projects/<yyyymmdd>_<title>/main.md の最初の H1 見出しをスライドタイトルとし、
readme.md からプロジェクトのフォルダーへの相対パスと合わせて表にする。
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lt_common import REPO_ROOT, Project, find_projects  # noqa: E402

README_PATH = REPO_ROOT / "readme.md"


def github_pages_url() -> str | None:
    """origin が GitHub ならば GitHub Pages の URL を推定する."""
    try:
        url = subprocess.run(
            ["git", "-C", str(REPO_ROOT), "remote", "get-url", "origin"],
            capture_output=True, text=True, check=True,
        ).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None
    m = re.search(r"github\.com[:/](?P<owner>[^/]+)/(?P<repo>[^/]+?)(?:\.git)?$", url)
    if not m:
        return None
    return f"https://{m.group('owner').lower()}.github.io/{m.group('repo')}/"


def _escape_cell(text: str) -> str:
    return text.replace("|", r"\|")


def _table(projects: list[Project], with_date: bool) -> str:
    if not projects:
        return "なし\n"
    lines = (
        ["| 発表日 | タイトル | フォルダー |", "| --- | --- | --- |"]
        if with_date
        else ["| タイトル | フォルダー |", "| --- | --- |"]
    )
    for p in projects:
        rel = p.path.relative_to(REPO_ROOT).as_posix()
        cells = [_escape_cell(p.title), f"[{rel}/]({quote(rel)}/)"]
        if with_date:
            cells.insert(0, p.date_label)
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"


def render(projects: list[Project]) -> str:
    pages = github_pages_url()
    pages_line = f"公開先: <{pages}>\n\n" if pages else ""
    return f"""# Lightning Talk

<!-- このファイルは tools/build_readme.py で自動生成している。直接編集しないこと。 -->

Nunu_3060 の Lightning Talk (LT) のスライドを置くリポジトリである。
スライドは [Marp](https://marp.app/) の Markdown で書き、HTML に変換して GitHub Pages で公開する。

{pages_line}## フォルダー構成

| パス | 内容 |
| --- | --- |
| `projects/<yyyymmdd>_<title>/` | LT 作成作業場所。スライド本体は `main.md` |
| `docs/` | GitHub Pages の公開フォルダー。HTML スライド `<yyyymmdd>_<title>.html` とスライド一覧 `index.html` |
| `tools/` | HTML スライド・スライド一覧・本 readme.md を生成する Python スクリプト |

未発表の LT はフォルダー名の日付部分を `yyyymmdd` のままにしておき、発表日が決まったら実際の日付に変更する。

## スライドの生成

[Marp CLI](https://github.com/marp-team/marp-cli) と Python 3.9 以上が必要である。

```sh
python tools/build_pages.py    # docs/ に HTML スライドと index.html を出力 (更新があったスライドのみ変換)
python tools/build_readme.py   # readme.md を出力
```

GitHub Pages の設定は「Deploy from a branch」で `main` ブランチの `/docs` フォルダーを指定する。

## スライド一覧

### 発表済み

{_table([p for p in projects if p.is_published], with_date=True)}
### 未発表

{_table([p for p in projects if not p.is_published], with_date=False)}"""


def main() -> int:
    text = render(find_projects())
    if README_PATH.is_file() and README_PATH.read_text(encoding="utf-8") == text:
        print("skip     readme.md")
    else:
        README_PATH.write_text(text, encoding="utf-8", newline="\n")
        print("update   readme.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
