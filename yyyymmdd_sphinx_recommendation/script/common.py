"""図を出力するスクリプトで共通に使う設定と処理。"""
import shutil
import subprocess
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
IMAGE_DIR = SCRIPT_DIR.parent / "image"

# 文字は gaia テーマの invert に合わせて明るい色にする。
TEXT_COLOR = "#fff8e1"
AI_LINE_COLOR = "#4fc3f7"  # AI の作業を表す枠線の色
AI_TEXT_COLOR = "#b3e5fc"  # AI の作業を表す文字の色
HUMAN_LINE_COLOR = "#f06292"  # 人間の作業を表す枠線の色
HUMAN_TEXT_COLOR = "#f8bbd0"  # 人間の作業を表す文字の色
FONT = "Yu Gothic Medium"  # 標準の Yu Gothic は線が細く、縮小すると読みにくい
DPI = 220

CHROME_CANDIDATES = [
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
    Path(r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"),
]


def render_dot(dot: str, output: Path) -> None:
    """DOT 言語の文字列を Graphviz で PNG に出力する。"""
    output.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["dot", "-Tpng", "-o", str(output)], input=dot.encode("utf-8"), check=True)


def find_chrome() -> str:
    """Google Chrome の実行ファイルのパスを返す。"""
    for candidate in CHROME_CANDIDATES:
        if candidate.exists():
            return str(candidate)
    found = shutil.which("chrome") or shutil.which("google-chrome")
    if found is None:
        raise FileNotFoundError("Google Chrome が見つからない。")
    return found


def screenshot(url: str, output: Path, width: int, height: int, scale: float) -> None:
    """Chrome のヘッドレスモードで、url のページを width x height (CSS ピクセル) で撮影する。

    scale はデバイスピクセル比で、出力される画像の大きさは width * scale x height * scale になる。
    """
    output.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [
            find_chrome(),
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            "--force-prefers-reduced-motion",
            f"--window-size={width},{height}",
            f"--force-device-scale-factor={scale}",
            "--virtual-time-budget=5000",  # Web フォントなどの読み込みを待つ
            f"--screenshot={output}",
            url,
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
