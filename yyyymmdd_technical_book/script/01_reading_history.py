"""読書遍歴の全体像を matplotlib で図にする。

「大学院」「就職後」「テストエンジニア」「趣味」の 4 つの時期を列にし、各列に読んだ本を上から順に並べる。
最初の 3 つの時期は時系列なので、下に時間の矢印を引く。趣味は仕事と時期が重なるため、色と枠線を変えて区別する。
"""
from dataclasses import dataclass

import matplotlib.pyplot as plt
from matplotlib.axes import Axes
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

from common import ACCENT_COLOR, DPI, HOBBY_COLOR, HOBBY_TEXT_COLOR, IMAGE_DIR, TEXT_COLOR, setup_matplotlib

OUTPUT = IMAGE_DIR / "01_reading_history.png"

COLUMN_WIDTH = 3.2  # 列の幅 (データ座標)
BOX_WIDTH = 2.95  # 本の箱の幅
BOX_HEIGHT = 0.9  # 本の箱の高さ
BOX_PITCH = 1.1  # 本の箱を縦に並べる間隔
TOP = 4.2  # 1 冊目の箱の中心の高さ


@dataclass(frozen=True)
class Period:
    """読書遍歴の 1 つの時期。"""

    name: str
    books: tuple[str, ...]  # 長い書名は改行を入れて箱に収める
    color: str  # 枠線の色
    title_color: str  # 時期の見出しの色
    linestyle: str


PERIODS = (
    Period("大学院", ("LaTeX美文書\n作成入門", "退屈なことは\nPythonにやらせよう", "詳説 正規表現"), ACCENT_COLOR, ACCENT_COLOR, "solid"),
    Period("就職後", ("リーダブルコード", "Python文法詳解", "Pythonによる\nデータ分析入門"), ACCENT_COLOR, ACCENT_COLOR, "solid"),
    Period(
        "テストエンジニア",
        ("ソフトウェア品質\n知識体系ガイド", "Jenkins実践入門", "Sphinxを\nはじめよう", "良いコード／悪いコード\nで学ぶ設計入門"),
        ACCENT_COLOR,
        ACCENT_COLOR,
        "solid",
    ),
    Period("趣味", ("リアルタイム\nグラフィックスの数学",), HOBBY_COLOR, HOBBY_TEXT_COLOR, "dashed"),
)


def draw_period(ax: Axes, index: int, period: Period) -> None:
    """1 つの時期の見出しと、その時期に読んだ本の箱を描く。"""
    x = index * COLUMN_WIDTH
    ax.text(x, TOP + 1.0, period.name, ha="center", va="center", color=period.title_color, fontsize=20, weight="bold")
    for row, book in enumerate(period.books):
        y = TOP - row * BOX_PITCH
        box = FancyBboxPatch(
            (x - BOX_WIDTH / 2, y - BOX_HEIGHT / 2), BOX_WIDTH, BOX_HEIGHT,
            boxstyle="round,pad=0,rounding_size=0.15",
            facecolor="none", edgecolor=period.color, linewidth=2, linestyle=period.linestyle,
        )
        ax.add_patch(box)
        ax.text(x, y, book, ha="center", va="center", color=TEXT_COLOR, fontsize=14, linespacing=1.3)


def draw_time_arrow(ax: Axes, period_count: int) -> None:
    """時系列に並ぶ時期の下に、時間の流れを表す矢印を引く。"""
    y = TOP - 4 * BOX_PITCH + 0.2
    start = -BOX_WIDTH / 2
    end = (period_count - 1) * COLUMN_WIDTH + BOX_WIDTH / 2
    arrow = FancyArrowPatch((start, y), (end, y), arrowstyle="-|>", mutation_scale=25, color=TEXT_COLOR, linewidth=2)
    ax.add_patch(arrow)
    ax.text(end, y - 0.35, "時間", ha="right", va="top", color=TEXT_COLOR, fontsize=15)


def main() -> None:
    setup_matplotlib()
    fig, ax = plt.subplots(figsize=(13, 6.2))
    for index, period in enumerate(PERIODS):
        draw_period(ax, index, period)
    draw_time_arrow(ax, period_count=3)  # 趣味は仕事と時期が重なるため、矢印の外に置く
    ax.text(3 * COLUMN_WIDTH, TOP - BOX_PITCH, "仕事と並行", ha="center", va="center", color=HOBBY_TEXT_COLOR, fontsize=15)

    ax.set_xlim(-COLUMN_WIDTH / 2, len(PERIODS) * COLUMN_WIDTH - COLUMN_WIDTH / 2)
    ax.set_ylim(TOP - 4 * BOX_PITCH - 0.4, TOP + 1.5)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.savefig(OUTPUT, transparent=True, bbox_inches="tight", dpi=DPI)


if __name__ == "__main__":
    main()
