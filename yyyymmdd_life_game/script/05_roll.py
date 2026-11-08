"""8 ページ: np.roll で盤面ごとずらし、8 方向分を足すと近傍の数になることを描く。"""
import matplotlib.pyplot as plt
import numpy as np
import numpy.typing as npt
from matplotlib.axes import Axes

import style

SIZE = 5


def show_counts(ax: Axes, counts: npt.NDArray[np.int64], title: str) -> None:
    """近傍の数を、数字入りのマス目として描く。"""
    style.show_cells(ax, np.zeros_like(counts), title=title, grid=True)
    for (r, c), n in np.ndenumerate(counts):
        if n > 0:
            ax.text(c, r, str(n), ha="center", va="center", fontsize=22, color=style.ACCENT_COLOR)


def main() -> None:
    style.setup()
    board: npt.NDArray[np.int64] = np.zeros((SIZE, SIZE), dtype=np.int64)
    board[2, 1:4] = 1  # 横向きのブリンカー

    shifted = np.roll(board, shift=(1, 0), axis=(0, 1))
    counts = sum(
        np.roll(board, shift=(di, dj), axis=(0, 1))
        for di in (-1, 0, 1)
        for dj in (-1, 0, 1)
        if (di, dj) != (0, 0)
    )
    assert isinstance(counts, np.ndarray)

    fig, axes = plt.subplots(1, 3, figsize=(14, 5.4))
    style.show_cells(axes[0], board, title="盤面", grid=True)
    style.show_cells(axes[1], shifted, title="下へ 1 つずらす\nshift=(1, 0)", grid=True)
    show_counts(axes[2], counts, "8 方向分を足す\n＝周囲の生きたセルの数")
    fig.tight_layout(w_pad=6)
    # 図と図の間に矢印を置く。
    for left, right, text in [(axes[0], axes[1], "→"), (axes[1], axes[2], "→\n×8")]:
        x = (left.get_position().x1 + right.get_position().x0) / 2
        y = (left.get_position().y0 + left.get_position().y1) / 2
        fig.text(x, y, text, ha="center", va="center", fontsize=30)
    style.save(fig, "05_roll.png")


if __name__ == "__main__":
    main()
