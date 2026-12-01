"""文書を作るときの依頼から報告までの流れを図にする。

12 ページで使う。AI の作業と人間の作業を色で分け、人間が確認する場面を挟むことを示す。
上段を左から右へ、下段を右から左へたどる。
"""
from common import (AI_LINE_COLOR, AI_TEXT_COLOR, DPI, FONT, HUMAN_LINE_COLOR, HUMAN_TEXT_COLOR, IMAGE_DIR,
                    TEXT_COLOR, render_dot)

OUTPUT = IMAGE_DIR / "02_workflow.png"

AI_STYLE = f'color="{AI_LINE_COLOR}", fontcolor="{AI_TEXT_COLOR}"'
HUMAN_STYLE = f'color="{HUMAN_LINE_COLOR}", fontcolor="{HUMAN_TEXT_COLOR}"'


def build_dot() -> str:
    """依頼 → 構成案 → 確認 → 執筆 → 報告 → 判断 の流れを 2 段で表す DOT を組み立てる。"""
    return f"""
digraph workflow {{
    graph [rankdir=TB, bgcolor=transparent, nodesep=0.9, ranksep=0.7, dpi={DPI}];
    node [shape=box, style=rounded, fontname="{FONT}", fontsize=20, penwidth=3, margin="0.35,0.12",
          width=2.6];
    edge [fontname="{FONT}", fontsize=17, color="{TEXT_COLOR}", fontcolor="{TEXT_COLOR}", penwidth=2];

    request [label="人間\\n依頼を書く", {HUMAN_STYLE}];
    plan [label="AI\\n構成案を出す", {AI_STYLE}];
    review [label="人間\\n確認・回答する", {HUMAN_STYLE}];
    write [label="AI\\n執筆・確認する", {AI_STYLE}];
    report [label="AI\\n作業報告を書く", {AI_STYLE}];
    judge [label="人間\\n報告を読んで判断", {HUMAN_STYLE}];

    {{ rank=same; request -> plan -> review; }}
    {{ rank=same; judge -> report -> write [dir=back]; }}
    review -> write;
    review:n -> plan:n [label="やり直し", style=dashed, constraint=false];
}}
"""


def main() -> None:
    render_dot(build_dot(), OUTPUT)


if __name__ == "__main__":
    main()
