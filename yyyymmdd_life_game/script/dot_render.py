"""Graphviz (dot コマンド) で図を描くための共通処理。"""
import subprocess

import style

# スライドの背景に合わせた、ノード・矢印の共通の見た目。
GRAPH_ATTRS = f'bgcolor="transparent", fontname="{style.FONT_NAME}", fontcolor="{style.TEXT_COLOR}", dpi=100'
NODE_ATTRS = (
    f'shape=box, style="rounded", color="{style.TEXT_COLOR}", penwidth=2, '
    f'fontname="{style.FONT_NAME}", fontcolor="{style.TEXT_COLOR}", fontsize=20, margin="0.3,0.15"'
)
EDGE_ATTRS = (
    f'color="{style.TEXT_COLOR}", penwidth=2, fontname="{style.FONT_NAME}", '
    f'fontcolor="{style.TEXT_COLOR}", fontsize=18'
)


def render(body: str, name: str, rankdir: str = "LR") -> None:
    """dot 言語のノード・矢印の記述 (body) から PNG を作り、image フォルダーに保存する。"""
    source = "\n".join([
        "digraph G {",
        f"  graph [{GRAPH_ATTRS}, rankdir={rankdir}];",
        f"  node [{NODE_ATTRS}];",
        f"  edge [{EDGE_ATTRS}];",
        body,
        "}",
    ])
    style.IMAGE_DIR.mkdir(exist_ok=True)
    subprocess.run(
        ["dot", "-Tpng", "-o", str(style.IMAGE_DIR / name)],
        input=source.encode("utf-8"),
        check=True,
    )
