"""図の見た目 (色・フォント・保存先) と、example を import するための設定をまとめる。

example のモジュールを使うスクリプトは、example のモジュールより先にこのモジュールを import する。
"""
import sys
from pathlib import Path

import matplotlib
import numpy as np
import numpy.typing as npt
from matplotlib.axes import Axes
from matplotlib.colors import ListedColormap
from matplotlib.figure import Figure

matplotlib.use("Agg")

SCRIPT_DIR = Path(__file__).resolve().parent
EXAMPLE_DIR = SCRIPT_DIR.parent / "example"
IMAGE_DIR = SCRIPT_DIR.parent / "image"

# example のモジュール (LifeGame など) を import できるようにする。
if str(EXAMPLE_DIR) not in sys.path:
    sys.path.insert(0, str(EXAMPLE_DIR))

TEXT_COLOR = "#fff8e1"  # gaia テーマの invert の文字色に合わせる
DEAD_COLOR = "#263238"  # 死んでいるセル
LIVE_COLOR = "#ffd54f"  # 生きているセル
GRID_COLOR = "#546e7a"  # 小さな盤面の罫線
ACCENT_COLOR = "#4fc3f7"  # 強調に使う色
SUB_COLOR = "#ff8a65"  # 2 種類目の強調に使う色

CELL_CMAP = ListedColormap([DEAD_COLOR, LIVE_COLOR])

FONT_NAME = "Yu Gothic"


def setup() -> None:
    """日本語を表示できるフォントと、文字の色を設定する。"""
    matplotlib.rcParams["font.family"] = FONT_NAME
    matplotlib.rcParams["font.size"] = 16
    matplotlib.rcParams["text.color"] = TEXT_COLOR
    matplotlib.rcParams["axes.labelcolor"] = TEXT_COLOR
    matplotlib.rcParams["xtick.color"] = TEXT_COLOR
    matplotlib.rcParams["ytick.color"] = TEXT_COLOR


def show_cells(ax: Axes, cells: npt.NDArray[np.int64], title: str = "", grid: bool = False) -> None:
    """0・1 の 2 次元配列を、セルの色で塗った画像として描く。"""
    ax.imshow(cells, cmap=CELL_CMAP, vmin=0, vmax=1, interpolation="nearest")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)
    if grid:
        rows, cols = cells.shape
        for i in range(rows + 1):
            ax.axhline(i - 0.5, color=GRID_COLOR, linewidth=1)
        for j in range(cols + 1):
            ax.axvline(j - 0.5, color=GRID_COLOR, linewidth=1)
    if title:
        ax.set_title(title, color=TEXT_COLOR, fontsize=24)


def save(fig: Figure, name: str) -> None:
    """背景を透明にして image フォルダーに保存する。

    日本語フォントでは tight_layout の余白の見積もりがずれ、上端の文字が切れることがある。
    bbox_inches="tight" で、実際に描かれた範囲に合わせて切り出す。
    """
    IMAGE_DIR.mkdir(exist_ok=True)
    fig.savefig(IMAGE_DIR / name, transparent=True, dpi=100, bbox_inches="tight", pad_inches=0.1)
