"""7・11 ページ: 256 × 256 の盤面で、1 世代の計算時間を実装ごとに測って棒グラフにする。"""
import platform
import timeit
from collections.abc import Callable

import matplotlib.pyplot as plt
import numpy as np

import style
from boards import make_game
from implementations import next_naive, next_roll

SIZE = 256
REPEAT = 5


def measure(func: Callable[[], object], number: int) -> float:
    """func を number 回呼ぶ計測を REPEAT 回行い、最も速い回の 1 回あたりの時間 (ms) を返す。"""
    return min(timeit.repeat(func, number=number, repeat=REPEAT)) / number * 1000


def main() -> None:
    game = make_game(size=SIZE, seed=1)
    cells_np = game.lattice.astype(np.uint8)
    cells_list: list[list[int]] = game.lattice.tolist()

    # 3 つの実装が同じ結果になることを確かめてから測る。
    expected = np.array(next_naive(cells_list))
    assert (next_roll(cells_np) == expected).all()
    game.next()
    assert (game.lattice == expected).all()

    results: dict[str, float] = {
        "純 Python\n（二重ループ）": measure(lambda: next_naive(cells_list), 3),
        "example の\nnext()": measure(game.next, 200),
        "np.roll のみ\n（規則を固定）": measure(lambda: next_roll(cells_np), 200),
    }

    print(f"Python {platform.python_version()}, numpy {np.__version__}, {platform.processor()}")
    base = next(iter(results.values()))
    for name, ms in results.items():
        print(f"{name.replace(chr(10), '')}: {ms:.2f} ms ({base / ms:.0f} 倍)")

    style.setup()
    fig, ax = plt.subplots(figsize=(12, 5.2))
    names = list(results.keys())
    values = list(results.values())
    colors = [style.SUB_COLOR, style.LIVE_COLOR, style.ACCENT_COLOR]
    bars = ax.barh(names, values, color=colors)
    ax.invert_yaxis()
    for bar, ms in zip(bars, values):
        label = f"{ms:.1f} ms" if ms == base else f"{ms:.1f} ms（{base / ms:.0f} 倍速い）"
        ax.text(bar.get_width() + base * 0.01, bar.get_y() + bar.get_height() / 2, label,
                va="center", fontsize=20)
    ax.set_xlim(0, base * 1.25)
    ax.set_xlabel("1 世代あたりの時間 [ms]（256 × 256、短いほど速い）", fontsize=18)
    ax.tick_params(axis="y", labelsize=18)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("bottom", "left"):
        ax.spines[side].set_color(style.TEXT_COLOR)
    fig.tight_layout()
    style.save(fig, "04_benchmark.png")


if __name__ == "__main__":
    main()
