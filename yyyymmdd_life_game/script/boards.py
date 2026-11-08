"""example の LifeGame を、乱数の種を固定した初期配置で作る。

LifeGame は種を指定せずに初期配置を作るため、図が毎回変わる。
図を再現できるように、作った後で盤面を種付きの乱数で置き換える。
"""
import numpy as np

import style  # noqa: F401  example を import できるようにする
from LifeGame import LifeGame

CONWAY: list[list[int]] = [[3], [2, 3]]


def make_game(
    rule: list[list[int]] | None = None,
    size: int = 128,
    probability: float = 0.3,
    seed: int = 1,
) -> LifeGame:
    game = LifeGame(rule=rule, width=size, height=size, probability=probability)
    rng = np.random.default_rng(seed)
    game.lattice = (rng.random((size, size)) < probability).astype(np.int64)
    return game


def run(game: LifeGame, generations: int) -> None:
    for _ in range(generations):
        game.next()
