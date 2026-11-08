"""3 ページ: 同じ盤面の数世代分のスナップショットを並べる。"""
import matplotlib.pyplot as plt

import style
from boards import make_game, run

GENERATIONS: list[int] = [0, 10, 50, 300]


def main() -> None:
    style.setup()
    game = make_game(size=96, seed=3)
    fig, axes = plt.subplots(1, len(GENERATIONS), figsize=(14, 4.2))
    done = 0
    for ax, generation in zip(axes, GENERATIONS):
        run(game, generation - done)
        done = generation
        style.show_cells(ax, game.lattice, title=f"{generation} 世代")
    fig.tight_layout()
    style.save(fig, "01_snapshots.png")


if __name__ == "__main__":
    main()
