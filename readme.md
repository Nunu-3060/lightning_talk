# Lightning Talk

<!-- このファイルは tools/build_readme.py で自動生成している。直接編集しないこと。 -->

Nunu_3060 の Lightning Talk (LT) のスライドを置くリポジトリである。
スライドは [Marp](https://marp.app/) の Markdown で書き、HTML に変換して GitHub Pages で公開する。

公開先: <https://nunu-3060.github.io/lightning_talk/>

## フォルダー構成

| パス | 内容 |
| --- | --- |
| `projects/<yyyymmdd>_<title>/` | LT 作成作業場所。スライド本体は `main.md` |
| `docs/` | GitHub Pages の公開フォルダー。HTML スライド `<yyyymmdd>_<title>.html` とスライド一覧 `index.html` |
| `tools/` | HTML スライド・スライド一覧・本 readme.md を生成する Python スクリプト |

未発表の LT はフォルダー名の日付部分を `yyyymmdd` のままにしておき、発表日が決まったら実際の日付に変更する。

## スライドの生成

[Marp CLI](https://github.com/marp-team/marp-cli) と Python 3.9 以上が必要である。

```sh
python tools/build_pages.py    # docs/ に HTML スライドと index.html を出力 (更新があったスライドのみ変換)
python tools/build_readme.py   # readme.md を出力
```

GitHub Pages の設定は「Deploy from a branch」で `main` ブランチの `/docs` フォルダーを指定する。

## スライド一覧

### 発表済み

| 発表日 | タイトル | フォルダー |
| --- | --- | --- |
| 2025/04/18 | お絵描き matplotlib | [projects/20250418_matplotlib_drawing/](projects/20250418_matplotlib_drawing/) |
| 2026/11/15 | テストエンジニアの仕事 | [projects/20261115_test_engineer/](projects/20261115_test_engineer/) |

### 未発表

| タイトル | フォルダー |
| --- | --- |
| セル・オートマトンの世界 | [projects/yyyymmdd_cellular_automaton/](projects/yyyymmdd_cellular_automaton/) |
| AI 時代の技術者倫理 | [projects/yyyymmdd_engineer_ethics/](projects/yyyymmdd_engineer_ethics/) |
| 学びに AI を如何に生かすか？ | [projects/yyyymmdd_learning_with_ai/](projects/yyyymmdd_learning_with_ai/) |
| Python によるライフゲームの実装 | [projects/yyyymmdd_life_game/](projects/yyyymmdd_life_game/) |
| Marp と AI で作る LT | [projects/yyyymmdd_lt_with_marp_and_ai/](projects/yyyymmdd_lt_with_marp_and_ai/) |
| Python によるクリエイティブコーディング | [projects/yyyymmdd_python_creative_coding/](projects/yyyymmdd_python_creative_coding/) |
| 仕事で使う Python | [projects/yyyymmdd_python_work/](projects/yyyymmdd_python_work/) |
| Sphinx と GitHub Pages のすすめ | [projects/yyyymmdd_sphinx_recommendation/](projects/yyyymmdd_sphinx_recommendation/) |
| 私の思い出の技術書 | [projects/yyyymmdd_technical_book/](projects/yyyymmdd_technical_book/) |
