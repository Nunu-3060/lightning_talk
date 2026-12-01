"""提案の全体像 (AI が書いた rst を Sphinx で HTML にし、GitHub Pages で公開する) を図にする。

6 ページで使う。
"""
from common import AI_LINE_COLOR, AI_TEXT_COLOR, DPI, FONT, IMAGE_DIR, TEXT_COLOR, render_dot

OUTPUT = IMAGE_DIR / "01_overview.png"


def build_dot() -> str:
    """AI → rst ファイル → HTML → GitHub Pages → 読者 の流れを表す DOT を組み立てる。"""
    return f"""
digraph overview {{
    graph [rankdir=LR, bgcolor=transparent, nodesep=0.4, ranksep=0.55, dpi={DPI}];
    node [shape=box, style=rounded, fontname="{FONT}", fontsize=20, color="{TEXT_COLOR}",
          fontcolor="{TEXT_COLOR}", penwidth=2, margin="0.3,0.12"];
    edge [fontname="{FONT}", fontsize=17, color="{TEXT_COLOR}", fontcolor="{TEXT_COLOR}", penwidth=2];

    ai [label="AI", color="{AI_LINE_COLOR}", fontcolor="{AI_TEXT_COLOR}", penwidth=3];
    rst [label="rst\\nファイル"];
    html [label="HTML"];
    pages [label="GitHub\\nPages"];
    reader [label="読者"];

    ai -> rst [label="書く"];
    rst -> html [label="Sphinx で\\nビルド"];
    html -> pages [label="push"];
    pages -> reader [label="URL で\\n読む"];
}}
"""


def main() -> None:
    render_dot(build_dot(), OUTPUT)


if __name__ == "__main__":
    main()
