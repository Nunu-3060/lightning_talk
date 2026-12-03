"""画像を出力するスクリプトで共通に使う定数と関数。"""
import subprocess
from pathlib import Path

import matplotlib.pyplot as plt

IMAGE_DIR = Path(__file__).resolve().parent.parent / "image"

TEXT_COLOR = "#fff8e1"  # gaia テーマの invert の文字色に合わせる
ACCENT_COLOR = "#4fc3f7"  # 強調色 1 (青): 仕事・学業の本
HOBBY_COLOR = "#f06292"  # 強調色 2 (桃): 趣味の本。julia.png の色に合わせる
# 強調色のままでは小さい文字が背景に埋もれるため、文字には明るくした色を使う (枠線・矢印は強調色のまま)
ACCENT_TEXT_COLOR = "#b3e5fc"  # 強調色 1 を明るくした文字色
HOBBY_TEXT_COLOR = "#f8bbd0"  # 強調色 2 を明るくした文字色。main.md の「こんな人に」と同じ色
FONT_NAME = "Yu Gothic"
# Graphviz では標準の太さだと細い線が潰れ、「屈」などの画数の多い字が欠けて見えるため、一段太い字体を使う
GRAPHVIZ_FONT_NAME = "Yu Gothic Medium"
DPI = 220  # 画素数が少ないと細い線が潰れるため、高い解像度で出力する。表示の大きさは main.md 側で指定する


def render_dot(dot: str, output: Path) -> None:
    """Graphviz の DOT 言語で書いた図を PNG に出力する。"""
    subprocess.run(["dot", "-Tpng", "-o", str(output)], input=dot.encode("utf-8"), check=True)


def setup_matplotlib() -> None:
    """日本語を表示でき、スライドで読める大きさの文字になるよう matplotlib を設定する。"""
    plt.rcParams["font.family"] = FONT_NAME
    plt.rcParams["font.size"] = 18
