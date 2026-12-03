---
marp: true
theme: gaia
class: invert
header: '2026/12/01'
paginate: true
style: |
  section, section h1, section h2, section h3, section header, section footer {
    font-family: Lato, "BIZ UDPGothic", sans-serif;
  }
  section code, section pre {
    font-family: "Roboto Mono", "BIZ UDGothic", monospace;
  }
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
    font-size: 0.62em;
  }
  section pre {
    font-size: 0.9em;
  }
  section table {
    font-size: 0.9em;
  }
---

<!-- _class: lead invert -->
<!-- _paginate: false -->

# Sphinx と GitHub Pages のすすめ

**Nunu_3060**
本職はテストエンジニア。
Claude Code を使って、興味のある分野の文書を作成・公開している。

---

## 目次

1. AI の答えは消えていく
2. Sphinx と GitHub Pages
3. 私のやり方
4. 注意点とまとめ

---

## 調べものの入口は AI になった

**分からないことは、まず AI に聞く**

* 検索して複数のページを読み比べる手間が減った
* 回答はすぐ返ってきて、追加の質問で深掘りもできる
* 専門外の分野でも、入口までは案内してもらえる

---

## でも、答えは流れて消える

**調べた結果が手元に残らない**

* 会話が長くなると、欲しい回答が履歴に埋もれる
* セッションが切れると、続きから聞けなくなる
* 何日か経つと、どの会話で聞いたか思い出せない

---

## チャットは会話であって資料ではない

**一問一答の断片には、全体の構造が無い**

* 章立ても目次も無く、読み返しにくい
* 前後の回答が食い違っても気付きにくい
* 人に渡すには、会話を整理し直す必要がある

---

## AI に「文書」を書かせて残す

**チャットの回答ではなく、文書の形で書かせる**

![w:1150](image/01_overview.png)

* AI が書いた rst ファイルを Sphinx で HTML にする
* HTML を GitHub Pages で公開し、URL で読めるようにする

---

![bg right:45% contain](image/03_sample_html.png)

## テキストから文書を作る

**Sphinx は rst を本の体裁の HTML にする**

```rst
はじめに
========

Sphinx は文書生成ツールである。

* 目次を自動で作る
* 全文検索ができる
```

右はこの rst をビルドした結果

---

![bg right:48% contain](image/04_published_doc.png)

## Sphinx は長い文書に強い

**複数のページを 1 冊にまとめる**

* 章立てから目次を作る
* 全ページを全文検索できる
* 別のページの節へリンクできる
* 数式・図・コードも載せられる

---

## テキストだから AI と相性が良い

**AI が書き、git が履歴を残し、ビルドが誤りを見つける**

* AI がファイルを直接書ける
* 直すときは差分だけで済む
* git で変更の履歴を残せる
* ビルド時の警告で、記法の誤りやリンク切れに気付ける

Python 製のツールで、Python の公式ドキュメントも Sphinx で作られている。拡張機能を入れると Markdown でも書ける。

---

## GitHub Pages で URL 1 つで読める

**GitHub のリポジトリから静的サイトを公開できる**

* 公開リポジトリなら無料で使える
* push すればサイトも更新される
* PC でもスマートフォンでも、ブラウザーで読める
* URL を渡すだけで人と共有できる

---

## 依頼はファイルに書いて渡す

**チャット欄ではなく、ファイルに書いて AI に読ませる**

* 題目・目的・対象読者を書く
* 文体・表記などの体裁の決まりを書く
* 共通部分は雛形にして使い回す
* 依頼の内容が手元に残り、後から見直せる

---

## まず構成案、確認してから執筆

**いきなり書かせず、人間が確認する場面を挟む**

![w:1150](image/02_workflow.png)

---

## 確認作業も AI に任せる

**AI に確認させ、人間は報告を読んで判断する**

* ビルド時の警告をゼロにする
* リンク切れを調べる
* サンプルコードを静的解析ツールで調べる
* 表記ゆれを直す
* 確認した結果を作業報告のファイルに書かせる

---

![bg right:30% contain](image/05_published_top.png)

## 数か月で 100 件程度の文書になった

**10 のグループに分けて公開している**

* 計算機科学・数学から、ゲーム制作・暮らしまで
* 興味を持ったことを 1 冊ずつ文書にしている
* 調べ直したいときは、自分の文書を読み返す

---

## AI の誤りも残ることに注意

**文書にすると、誤りも一緒に残る**

* 出典を確認させ、人間が読んで直す
* 公開する前に、公開してよい内容か確かめる
* 業務の情報など公開できないものは、ローカルでビルドして読むだけでも役に立つ

---

## 何でも文書にする必要は無い

**残す価値のある調べものだけを文書にする**

| 向いている | 向いていない |
| --- | --- |
| 体系的に学びたい分野 | 1 回聞けば済む質問 |
| 何度も読み返す手順 | すぐ古くなる情報 |
| 人に説明したいこと | 一時的な作業のメモ |

向いていないものは、チャットのままでよい。

---

## まとめ

* AI の答えは、チャットのままだと流れて消える
* AI に文書を書かせ、Sphinx で読める形にまとめる
* GitHub Pages で公開すると、URL 1 つで読める・渡せる

AI で調べた結果を残す方法の 1 つとして、こういうやり方もある。

---

<!-- _class: refs invert -->

## 参考文献

* Sphinx ドキュメント
  <https://www.sphinx-doc.org/ja/master/>
* reStructuredText 入門 (Sphinx ドキュメント)
  <https://www.sphinx-doc.org/ja/master/usage/restructuredtext/basics.html>
* MyST Parser (Sphinx で Markdown を使う拡張機能)
  <https://myst-parser.readthedocs.io/>
* GitHub Pages のドキュメント
  <https://docs.github.com/ja/pages>
* Python ドキュメント
  <https://docs.python.org/ja/3/>
* 発表者が公開している文書の一覧
  <https://nunu-3060.github.io/sphinx_docs/>
