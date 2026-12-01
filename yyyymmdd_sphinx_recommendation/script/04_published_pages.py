"""公開中の文書のページを撮影する。

* 04_published_doc.png (8 ページ): Sphinx で作った文書の画面。左に目次、上に検索欄がある。
* 05_published_top.png (14 ページ): 公開先のトップページのうち、グループ名の一覧の部分。
  トップページには文書の件数も書かれているが、スライドでは件数をぼかすので写さない。

公開先のページの見た目が変わった場合は、切り抜く範囲 (TOP_CROP) を見直す。
"""
from pathlib import Path

from PIL import Image

from common import IMAGE_DIR, screenshot

DOC_URL = "https://nunu-3060.github.io/sphinx_docs_software_development/python_introduction_sphinx/"
TOP_URL = "https://nunu-3060.github.io/sphinx_docs/"

DOC_OUTPUT = IMAGE_DIR / "04_published_doc.png"
TOP_OUTPUT = IMAGE_DIR / "05_published_top.png"

SCALE = 2.0
# 文書の画面の大きさ (CSS ピクセル)。sphinx_rtd_theme がサイドバーを表示する、なるべく狭い幅にする。
DOC_WIDTH = 900
DOC_HEIGHT = 600
# トップページから切り抜く範囲 (CSS ピクセルでの左, 上, 右, 下)。グループ名の箇条書きだけを含む。
TOP_CROP = (240, 145, 560, 410)


def crop(path: Path, box: tuple[int, int, int, int]) -> None:
    """画像を CSS ピクセルで指定した範囲に切り抜く。"""
    with Image.open(path) as image:
        left, top, right, bottom = (int(value * SCALE) for value in box)
        cropped = image.crop((left, top, right, bottom))
    cropped.save(path)


def main() -> None:
    screenshot(DOC_URL, DOC_OUTPUT, DOC_WIDTH, DOC_HEIGHT, SCALE)
    screenshot(TOP_URL, TOP_OUTPUT, 1280, 720, SCALE)
    crop(TOP_OUTPUT, TOP_CROP)


if __name__ == "__main__":
    main()
