"""4 ページ: 中央のセルと周囲 8 セルから、次の世代の中央のセルが決まる様子を描く。"""
import matplotlib.pyplot as plt
import numpy as np
import numpy.typing as npt
from matplotlib.patches import Rectangle

import style

# (見出し, 現在の 3 × 3, 次の世代の中央)
CASES: list[tuple[str, list[list[int]], int]] = [
    ("誕生：周囲が 3", [[1, 0, 0], [0, 0, 1], [0, 1, 0]], 1),
    ("生存：周囲が 2", [[0, 1, 0], [0, 1, 0], [0, 0, 1]], 1),
    ("過疎：周囲が 1", [[0, 0, 0], [0, 1, 0], [0, 0, 1]], 0),
    ("過密：周囲が 4", [[1, 0, 1], [0, 1, 0], [1, 0, 1]], 0),
]


def main() -> None:
    style.setup()
    fig, axes = plt.subplots(2, len(CASES), figsize=(14, 5.6), gridspec_kw={"height_ratios": [3, 1]})
    for col, (title, before, after) in enumerate(CASES):
        cells: npt.NDArray[np.int64] = np.array(before, dtype=np.int64)
        top = axes[0, col]
        style.show_cells(top, cells, title=title, grid=True)
        top.add_patch(Rectangle((0.5, 0.5), 1, 1, fill=False, edgecolor=style.ACCENT_COLOR, linewidth=4))

        bottom = axes[1, col]
        style.show_cells(bottom, np.array([[after]], dtype=np.int64), grid=True)
        bottom.add_patch(Rectangle((-0.5, -0.5), 1, 1, fill=False, edgecolor=style.ACCENT_COLOR, linewidth=4))
        bottom.set_xlabel("次の世代：" + ("生" if after else "死"), fontsize=24)
    fig.tight_layout()
    style.save(fig, "02_rules.png")


if __name__ == "__main__":
    main()
