---
marp: true
theme: gaia
class: invert
header: '2026/11/08'
paginate: true
style: |
  section {
    font-size: 28px;
  }
  section.lead h1 {
    font-size: 1.6em;
  }
  section.lead p {
    font-size: 0.9em;
  }
  section.refs ul {
    font-size: 0.6em;
  }
  section pre {
    font-size: 0.95em;
  }
  section p.note {
    font-size: 0.8em;
  }
  section img {
    display: block;
    margin: 0 auto;
  }
  section.pair p {
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 40px;
  }
  section.pair img {
    margin: 0;
  }
---

<!-- _class: lead invert -->
<!-- _paginate: false -->

# Python によるライフゲームの実装

**Nunu_3060**
本職はテストエンジニア。
仕事でも趣味でも Python を扱っている。

---

## 目次

1. ライフゲームとは
2. 素朴な実装
3. numpy で高速化
4. tkinter で可視化
5. まとめ

---

## 単純な規則で模様が動き続ける

![w:1100](image/01_snapshots.png)

ランダムな初期配置から、同じ規則で全セルを一斉に更新し続けた結果である。

---

## 規則は「誕生 3、生存 2・3」だけ

![h:360](image/02_rules.png)

* 周囲 8 セルのうち、生きたセルの数で次の世代が決まる
* 上記以外の場合、セルは死ぬ（または死んだまま）

---

## 静物・振動子・移動物体が現れる

![h:440](image/03_patterns.png)

グライダーは 4 世代で斜めに 1 セル進む。

---

## 二重ループで素朴に書く

```python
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
```

全セルについて、周囲 8 セルを 1 つずつ数える。

---

## 素朴な実装は 1 世代に約 130 ms かかる

* 256 × 256 の盤面で計測した
* 約 6.5 万セル × 8 近傍 ＝ 約 52 万回の足し算を Python のループで回す
* 1 秒間に 8 世代程度しか進まず、アニメーションとしては遅い

---

## 近傍は「盤面ごとずらして足す」

![w:1000](image/05_roll.png)

* `np.roll` は配列をずらし、はみ出した分を反対側に戻す
* 8 方向にずらした盤面を足すと、各セルの近傍の数になる

---

## ずらして足すコード

```python
def next(self) -> None:
    # 可読性のために PEP8 に違反した記述にしている。
    neighbour: np.typing.NDArray[np.int64] = (
        np.roll(self.lattice, shift=(-1, -1), axis=(0, 1)) +
        np.roll(self.lattice, shift=( 1, -1), axis=(0, 1)) +
        np.roll(self.lattice, shift=(-1,  1), axis=(0, 1)) +
        np.roll(self.lattice, shift=( 1,  1), axis=(0, 1)) +
        np.roll(self.lattice, shift=( 0, -1), axis=(0, 1)) +
        np.roll(self.lattice, shift=( 0,  1), axis=(0, 1)) +
        np.roll(self.lattice, shift=(-1,  0), axis=(0, 1)) +
        np.roll(self.lattice, shift=( 1,  0), axis=(0, 1))
    )
```

* Python のループが消え、セルごとの計算は numpy の内部で行われる
* 上下・左右の端は反対側とつながる（トーラス）

---

## 規則はマスクで一括適用する

```python
lattice: np.typing.NDArray[np.int64] = np.zeros_like(self.lattice)
for i, neighbour_counts in enumerate(self.rule):
    b: np.typing.NDArray[np.bool] = self.lattice == i
    for j in neighbour_counts:
        lattice[b & (neighbour == j)] = 1
self.lattice = lattice
```

* `self.rule` は `[[3], [2, 3]]`：`[誕生の条件, 生存の条件]`
* 今の状態 `i` と近傍の数 `j` の組ごとに、条件に合うセルをまとめて 1 にする

---

## numpy で数十倍速くなる

![w:1000](image/04_benchmark.png)

<p class="note">256 × 256 の盤面で 1 世代を計算する時間。example は規則を汎用的に扱う分、規則を固定した最小の実装より遅い。</p>

---

## 規則のリストを変えるだけで別の世界になる

![w:1050](image/06_rule_variants.png)

<p class="note">同じ初期配置（密度 0.5）から 200 世代後。計算のコードは同じで、渡す規則だけが違う。</p>

---

## 計算・画像化・表示を分ける

![h:430](image/07_classes.png)

計算の `LifeGame` は tkinter に依存しないので、単体で試験・計測できる。

---

## 配列を画像にして表示する

![w:1100](image/08_image_flow.png)

* 0・1 の配列を、マスクで一括して色の配列に置き換える
* `NEAREST` で拡大し、セルの境界をぼかさない
* tkinter で表示できる形式（`PhotoImage`）に変換し、ラベルに貼る

---

## `after()` でメインループを止めずに動かす

```python
def next(self) -> None:
    self.lifegameimage.next()
    self.image = self.lifegameimage.image_tk()
    self.label.configure(image=self.image)
    self._after_id = self.after(self.interval, self.next)
    return None
```

* `after()` は、指定した時間の後に関数を呼ぶよう予約する
* 自分自身を予約し直すことで、画面の操作を受け付けながら更新を続ける
* `PhotoImage` は参照が無くなると消えるため、`self.image` に保持する

---

<!-- _class: invert pair -->

## 規則・色・境界を GUI で設定できる

![h:300](image/09_gui_settings.png) ![h:420](image/09_gui_board.png)

<p class="note">設定画面（左）で規則・色・境界などを選び、start を押すと盤面（右）が動き出す。</p>

---

## まとめ

* ライフゲームは「誕生 3、生存 2・3」の規則だけで複雑に動く
* numpy：盤面ごとずらして足すと、ループが消えて数十倍速くなる
* 規則をリストで持てば、別の規則も同じコードで試せる
* tkinter：計算・画像化・表示を分け、`after()` で更新し続ける

---

<!-- _class: refs invert -->

## 参考文献

* M. Gardner, "Mathematical Games: The fantastic combinations of John Conway's new solitaire game "life"", Scientific American, Vol. 223, No. 4, pp. 120–123, 1970. doi:10.1038/scientificamerican1070-120
* Wikipedia, "Conway's Game of Life", <https://en.wikipedia.org/wiki/Conway%27s_Game_of_Life>
* Wikipedia, "Life-like cellular automaton", <https://en.wikipedia.org/wiki/Life-like_cellular_automaton>
* NumPy, "numpy.roll", <https://numpy.org/doc/stable/reference/generated/numpy.roll.html>
* Python, "tkinter — Python interface to Tcl/Tk", <https://docs.python.org/3/library/tkinter.html>
* Pillow, "ImageTk module", <https://pillow.readthedocs.io/en/stable/reference/ImageTk.html>
