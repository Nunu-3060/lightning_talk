"""12 ページ: 同じ初期配置から、規則だけを変えて同じ世代数 (200 世代) だけ進めた盤面を並べる。"""
import matplotlib.pyplot as plt

import style
from boards import CONWAY, make_game, run

GENERATIONS = 200

# (見出し, example の LifeGame に渡す規則 [[誕生], [生存]])
RULES: list[tuple[str, list[list[int]]]] = [
    ("ライフゲーム\n[[3], [2, 3]]", CONWAY),
    ("HighLife\n[[3, 6], [2, 3]]", [[3, 6], [2, 3]]),
    ("Day & Night\n[[3, 6, 7, 8], [3, 4, 6, 7, 8]]", [[3, 6, 7, 8], [3, 4, 6, 7, 8]]),
]


def main() -> None:
    style.setup()
    fig, axes = plt.subplots(1, len(RULES), figsize=(14, 5.6))
    for ax, (title, rule) in zip(axes, RULES):
        game = make_game(rule=rule, size=96, probability=0.5, seed=7)
        run(game, GENERATIONS)
        style.show_cells(ax, game.lattice, title=title)
    fig.tight_layout()
    style.save(fig, "06_rule_variants.png")


if __name__ == "__main__":
    main()
