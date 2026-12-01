"""7 ページの rst の例 (sample_sphinx/index.rst) を Sphinx でビルドし、出力された HTML を撮影する。

ビルド結果は一時フォルダーに出力し、撮影後に削除する。
左側の目次 (サイドバー) は 8 ページで見せるので、本文の部分だけを切り抜く。下のフッターも除く。
"""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

from common import IMAGE_DIR, SCRIPT_DIR, screenshot

SOURCE_DIR = SCRIPT_DIR / "sample_sphinx"
OUTPUT = IMAGE_DIR / "03_sample_html.png"

WIDTH = 1100  # sphinx_rtd_theme がサイドバーを表示する幅 (CSS ピクセル)
HEIGHT = 520
SCALE = 2.0
SIDEBAR_WIDTH = 300  # sphinx_rtd_theme のサイドバーの幅 (CSS ピクセル)
CONTENT_WIDTH = 560  # 本文として残す幅 (CSS ピクセル)
CONTENT_HEIGHT = 270  # 本文として残す高さ (CSS ピクセル)。下にあるフッターは写さない。


def build_html(output_dir: Path) -> Path:
    """sample_sphinx を HTML にビルドし、index.html のパスを返す。"""
    subprocess.run(
        [sys.executable, "-m", "sphinx", "-b", "html", "-q", "-W", str(SOURCE_DIR), str(output_dir)],
        check=True,
    )
    return output_dir / "index.html"


def crop_content(path: Path) -> None:
    """撮影した画像からサイドバーを除き、本文の部分だけを残す。"""
    with Image.open(path) as image:
        box = (
            int(SIDEBAR_WIDTH * SCALE),
            0,
            int((SIDEBAR_WIDTH + CONTENT_WIDTH) * SCALE),
            int(CONTENT_HEIGHT * SCALE),
        )
        cropped = image.crop(box)
    cropped.save(path)


def main() -> None:
    with tempfile.TemporaryDirectory() as temp:
        index = build_html(Path(temp))
        screenshot(index.as_uri(), OUTPUT, WIDTH, HEIGHT, SCALE)
    crop_content(OUTPUT)


if __name__ == "__main__":
    main()
