"""5 ページ: 静物 (ブロック)・振動子 (ブリンカー)・移動物体 (グライダー) の時間変化を描く。"""
import matplotlib.pyplot as plt
import numpy as np
import numpy.typing as npt

import style
from implementations import next_roll

SIZE = 6

# (見出し, 生きているセルの座標 (行, 列), 描く世代数)
PATTERNS: list[tuple[str, list[tuple[int, int]], int]] = [
    ("静物：ブロック", [(2, 2), (2, 3), (3, 2), (3, 3)], 2),
    ("振動子：ブリンカー", [(2, 1), (2, 2), (2, 3)], 3),
    ("移動物体：グライダー", [(0, 1), (1, 2), (2, 0), (2, 1), (2, 2)], 5),
]


def history(live: list[tuple[int, int]], generations: int) -> list[npt.NDArray[np.uint8]]:
    cells: npt.NDArray[np.uint8] = np.zeros((SIZE, SIZE), dtype=np.uint8)
    for r, c in live:
        cells[r, c] = 1
    result = [cells]
    for _ in range(generations - 1):
        cells = next_roll(cells)
        result.append(cells)
    return result


def main() -> None:
    style.setup()
    columns = max(n for _, _, n in PATTERNS)
    fig, axes = plt.subplots(len(PATTERNS), columns, figsize=(14, 8))
    for row, (title, live, generations) in enumerate(PATTERNS):
        frames = history(live, generations)
        for col in range(columns):
            ax = axes[row, col]
            if col < len(frames):
                style.show_cells(ax, frames[col].astype(np.int64), grid=True)
                ax.set_xlabel(f"{col} 世代", fontsize=22)
            else:
                ax.axis("off")
        axes[row, 0].set_ylabel(title, fontsize=26, rotation=0, ha="right", va="center", labelpad=10)
    fig.tight_layout()
    style.save(fig, "03_patterns.png")


if __name__ == "__main__":
    main()
