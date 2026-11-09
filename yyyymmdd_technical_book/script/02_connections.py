"""昔読んだ本が、後の仕事や趣味のどこで生きているかを Graphviz で図にする。

本をノード、生きている場面への繋がりを矢印にし、矢印にテーマ名を添える。
左から右へ時間が進むように並べ、趣味の本と作品は色を変えて区別する。
"""
from common import (ACCENT_COLOR, ACCENT_TEXT_COLOR, DPI, GRAPHVIZ_FONT_NAME, HOBBY_COLOR, HOBBY_TEXT_COLOR, IMAGE_DIR,
                    TEXT_COLOR, render_dot)

OUTPUT = IMAGE_DIR / "02_connections.png"


def build_dot() -> str:
    """本と活用先のノード、テーマ名を添えた矢印を表す DOT を組み立てる。"""
    return f"""
digraph connections {{
    graph [rankdir=LR, bgcolor=transparent, nodesep=0.25, ranksep=0.9, dpi={DPI}];
    # Graphviz は Yu Gothic の文字幅を狭く見積もり、文字が枠に接するため、左右の余白 (margin) を広めに取る
    node [shape=box, style=rounded, fontname="{GRAPHVIZ_FONT_NAME}", fontsize=16, color="{ACCENT_COLOR}",
          fontcolor="{TEXT_COLOR}", penwidth=2, margin="0.35,0.08", width=2.8];
    edge [color="{TEXT_COLOR}", fontname="{GRAPHVIZ_FONT_NAME}", fontsize=16, fontcolor="{ACCENT_TEXT_COLOR}",
          penwidth=2];

    # 上から 文書・可読性・自動化・テキスト処理・配列計算 の順に並べる。
    # rankdir=LR では後に書いた繋がりほど上に置かれるため、下に置くものから書く。
    analysis [label="Pythonによる\nデータ分析入門"];
    graphics [label="リアルタイム\nグラフィックスの数学", color="{HOBBY_COLOR}", style="rounded,dashed"];
    julia [label="作品：\nJulia 集合", shape=plain, fontcolor="{HOBBY_TEXT_COLOR}"];
    analysis -> graphics [label="配列で一括計算"];
    graphics -> julia [label="画素ごとに色を計算"];

    regex [label="詳説 正規表現"];
    log [label="業務のログ解析", shape=plain];
    regex -> log [label="テキスト処理"];

    boring [label="退屈なことは\nPythonにやらせよう"];
    jenkins [label="Jenkins実践入門"];
    boring -> jenkins [label="自動化"];

    readable [label="リーダブルコード"];
    good_code [label="良いコード／悪いコード\nで学ぶ設計入門"];
    readable -> good_code [label="可読性・保守性"];

    latex [label="LaTeX美文書\n作成入門"];
    sphinx [label="Sphinxを\nはじめよう"];
    latex -> sphinx [label="文書の構造"];
}}
"""


def main() -> None:
    render_dot(build_dot(), OUTPUT)


if __name__ == "__main__":
    main()
