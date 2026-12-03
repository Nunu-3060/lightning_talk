"""GitHub Pages 用に LT スライド (HTML) とスライド一覧 (index.html) を docs/ に出力する.

使い方 (リポジトリのルートで実行):

    python tools/build_pages.py            # 更新があったスライドだけ変換
    python tools/build_pages.py --force    # 全スライドを変換し直す
    python tools/build_pages.py --prune    # 対応するプロジェクトがない HTML を削除

* projects/<yyyymmdd>_<title>/main.md を docs/<yyyymmdd>_<title>.html に変換する。
* 画像などのローカルファイルは data URI として HTML に埋め込むため、
  docs/ には HTML 1 枚だけを置けばよい。
* 「main.md + 参照しているローカルファイル + 本スクリプト」のハッシュを HTML 末尾に
  埋め込み、ハッシュが変わったスライドだけを再変換する
  (git clone 直後でも不要な再変換が起きないよう、更新日時は使わない)。
* 変換には Marp CLI (https://github.com/marp-team/marp-cli) を使う。
  `marp` コマンドがなければ `npx @marp-team/marp-cli` を使う。
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import html
import mimetypes
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import unquote

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lt_common import DOCS_DIR, Project, find_projects  # noqa: E402

HASH_MARK = "lt-source-hash"
_HASH_RE = re.compile(rf"<!-- {HASH_MARK}: ([0-9a-f]{{64}}) -->")

# Markdown の画像記法 ![alt](path "title") と HTML の src="path"
_MD_IMAGE_RE = re.compile(r'(!\[[^\]]*\]\()(<[^>]+>|[^)\s]+)((?:\s+"[^"]*")?\))')
_SRC_ATTR_RE = re.compile(r'(\bsrc=")([^"]+)(")')
_FENCE_RE = re.compile(r"^\s*(```|~~~)")
_INLINE_CODE_RE = re.compile(r"(`+)(?:.+?)\1")

mimetypes.add_type("image/svg+xml", ".svg")
mimetypes.add_type("image/webp", ".webp")


# ---------------------------------------------------------------------------
# Markdown の前処理 (ローカル画像を data URI に置換)
# ---------------------------------------------------------------------------
def _is_local(ref: str) -> bool:
    return not re.match(r"^(?:[a-zA-Z][a-zA-Z0-9+.-]*:|//|#)", ref)


def _resolve(base: Path, ref: str) -> Path | None:
    ref = unquote(ref.strip("<>").split("#", 1)[0].split("?", 1)[0])
    if not ref or not _is_local(ref):
        return None
    path = (base / ref).resolve()
    return path if path.is_file() else None


def _data_uri(path: Path) -> str:
    mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode('ascii')}"


def _replace_outside_inline_code(line: str, func) -> str:
    """インラインコード (`...`) の外側だけに func を適用する."""
    out, pos = [], 0
    for m in _INLINE_CODE_RE.finditer(line):
        out.append(func(line[pos : m.start()]))
        out.append(m.group(0))
        pos = m.end()
    out.append(func(line[pos:]))
    return "".join(out)


def inline_local_files(md_path: Path) -> tuple[str, list[Path]]:
    """ローカル画像を data URI に置き換えた Markdown と、参照したファイルの一覧を返す.

    コードブロックとインラインコードの中は書き換えない。
    """
    base = md_path.parent
    used: list[Path] = []

    def repl(m: re.Match) -> str:
        path = _resolve(base, m.group(2))
        if path is None:
            return m.group(0)
        used.append(path)
        return m.group(1) + _data_uri(path) + m.group(3)

    def process(text: str) -> str:
        text = _MD_IMAGE_RE.sub(repl, text)
        return _SRC_ATTR_RE.sub(repl, text)

    lines = md_path.read_text(encoding="utf-8").splitlines(keepends=True)
    in_fence = False
    result = []
    for line in lines:
        if _FENCE_RE.match(line):
            in_fence = not in_fence
            result.append(line)
        elif in_fence:
            result.append(line)
        else:
            result.append(_replace_outside_inline_code(line, process))
    return "".join(result), used


# ---------------------------------------------------------------------------
# 変換
# ---------------------------------------------------------------------------
def marp_command() -> list[str]:
    exe = shutil.which("marp")
    if exe:
        return [exe]
    npx = shutil.which("npx")
    if npx:
        return [npx, "--yes", "@marp-team/marp-cli"]
    sys.exit("error: Marp CLI が見つかりません。`npm install -g @marp-team/marp-cli` でインストールしてください。")


def source_hash(project: Project, used_files: list[Path]) -> str:
    h = hashlib.sha256()
    h.update(Path(__file__).read_bytes())  # 変換方法が変わったら全再変換
    h.update(project.slide_md.read_bytes())
    for path in sorted(set(used_files)):
        h.update(str(path.relative_to(project.path) if path.is_relative_to(project.path) else path).encode())
        h.update(path.read_bytes())
    return h.hexdigest()


def stored_hash(html_path: Path) -> str | None:
    if not html_path.is_file():
        return None
    with html_path.open("rb") as f:
        f.seek(max(0, html_path.stat().st_size - 4096))
        tail = f.read().decode("utf-8", errors="ignore")
    m = _HASH_RE.search(tail)
    return m.group(1) if m else None


def convert(project: Project, markdown: str, digest: str, marp: list[str]) -> None:
    out = DOCS_DIR / project.html_name
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "slide.md"
        dst = Path(tmp) / "slide.html"
        src.write_text(markdown, encoding="utf-8")
        # --html: main.md 内の <p class="note"> などの HTML タグを有効にする
        cmd = [*marp, "--html", "--no-config-file", str(src), "-o", str(dst)]
        proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if proc.returncode != 0 or not dst.is_file():
            raise RuntimeError(f"marp failed for {project.name}:\n{proc.stdout}\n{proc.stderr}")
        content = dst.read_text(encoding="utf-8")
    out.write_text(f"{content}\n<!-- {HASH_MARK}: {digest} -->\n", encoding="utf-8", newline="\n")


# ---------------------------------------------------------------------------
# index.html
# ---------------------------------------------------------------------------
INDEX_TEMPLATE = """<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Lightning Talk スライド一覧</title>
<style>
  body {{ font-family: "Segoe UI", "Hiragino Sans", "Yu Gothic UI", Meiryo, sans-serif;
         max-width: 860px; margin: 2rem auto; padding: 0 1rem; color: #222; line-height: 1.6; }}
  h1 {{ border-bottom: 2px solid #455a64; padding-bottom: .3rem; }}
  h2 {{ margin-top: 2.2rem; color: #455a64; }}
  table {{ border-collapse: collapse; width: 100%; }}
  th, td {{ text-align: left; padding: .45rem .7rem; border-bottom: 1px solid #ddd; }}
  th {{ background: #eceff1; }}
  td.date {{ white-space: nowrap; width: 8em; font-variant-numeric: tabular-nums; }}
  a {{ color: #1565c0; text-decoration: none; }}
  a:hover {{ text-decoration: underline; }}
  .empty {{ color: #777; }}
</style>
</head>
<body>
<h1>Lightning Talk スライド一覧</h1>
<h2>発表済み</h2>
{published}
<h2>未発表</h2>
{unpublished}
</body>
</html>
"""


def _table(projects: list[Project], with_date: bool) -> str:
    if not projects:
        return '<p class="empty">なし</p>'
    head = "<tr><th>発表日</th><th>タイトル</th></tr>" if with_date else "<tr><th>タイトル</th></tr>"
    rows = []
    for p in projects:
        link = f'<a href="{html.escape(p.html_name)}">{html.escape(p.title)}</a>'
        date = f'<td class="date">{p.date_label}</td>' if with_date else ""
        rows.append(f"<tr>{date}<td>{link}</td></tr>")
    return "<table>\n" + head + "\n" + "\n".join(rows) + "\n</table>"


def build_index(projects: list[Project]) -> bool:
    text = INDEX_TEMPLATE.format(
        published=_table([p for p in projects if p.is_published], with_date=True),
        unpublished=_table([p for p in projects if not p.is_published], with_date=False),
    )
    return _write_if_changed(DOCS_DIR / "index.html", text)


def _write_if_changed(path: Path, text: str) -> bool:
    if path.is_file() and path.read_text(encoding="utf-8") == text:
        return False
    path.write_text(text, encoding="utf-8", newline="\n")
    return True


# ---------------------------------------------------------------------------
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--force", action="store_true", help="更新の有無に関わらず全スライドを変換する")
    parser.add_argument("--prune", action="store_true", help="対応するプロジェクトがない docs/*.html を削除する")
    parser.add_argument("-j", "--jobs", type=int, default=os.cpu_count() or 1, help="並列変換数")
    args = parser.parse_args()

    DOCS_DIR.mkdir(exist_ok=True)
    # GitHub Pages の Jekyll 処理を無効にし、docs/ をそのまま公開する
    _write_if_changed(DOCS_DIR / ".nojekyll", "")

    projects = find_projects()
    todo = []
    for p in projects:
        markdown, used = inline_local_files(p.slide_md)
        digest = source_hash(p, used)
        if args.force or stored_hash(DOCS_DIR / p.html_name) != digest:
            todo.append((p, markdown, digest))
        else:
            print(f"skip     {p.html_name}")

    failed = 0
    if todo:
        marp = marp_command()
        with ThreadPoolExecutor(max_workers=max(1, args.jobs)) as ex:
            futures = {ex.submit(convert, p, md, d, marp): p for p, md, d in todo}
            for fut, p in futures.items():
                try:
                    fut.result()
                    print(f"convert  {p.html_name}")
                except Exception as e:  # noqa: BLE001
                    failed += 1
                    print(f"FAILED   {p.html_name}: {e}", file=sys.stderr)

    expected = {p.html_name for p in projects} | {"index.html"}
    for orphan in sorted(f for f in DOCS_DIR.glob("*.html") if f.name not in expected):
        if args.prune:
            orphan.unlink()
            print(f"removed  {orphan.name}")
        else:
            print(f"warning: 対応するプロジェクトがありません: docs/{orphan.name} (--prune で削除)")

    print(("update   " if build_index(projects) else "skip     ") + "index.html")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
