"""速度を比べるための、example 以外のライフゲームの実装。

* next_naive: 純 Python の二重ループ。スライドに載せるコードと同じもの。
* next_roll: np.roll だけを使い、規則を B3/S23 に固定した最小の実装。
"""
import numpy as np
import numpy.typing as npt


def next_naive(cells: list[list[int]]) -> list[list[int]]:
    h, w = len(cells), len(cells[0])
    new = [[0] * w for _ in range(h)]
    for i in range(h):
        for j in range(w):
            n = 0
            for di in (-1, 0, 1):
                for dj in (-1, 0, 1):
                    if (di, dj) != (0, 0):
                        n += cells[(i + di) % h][(j + dj) % w]
            alive = cells[i][j] == 1
            new[i][j] = int(n == 3 or (alive and n == 2))
    return new


def next_roll(cells: npt.NDArray[np.uint8]) -> npt.NDArray[np.uint8]:
    neighbour = sum(
        np.roll(cells, shift=(di, dj), axis=(0, 1))
        for di in (-1, 0, 1)
        for dj in (-1, 0, 1)
        if (di, dj) != (0, 0)
    )
    born_or_survive: npt.NDArray[np.bool_] = (neighbour == 3) | ((cells == 1) & (neighbour == 2))
    return born_or_survive.astype(np.uint8)
