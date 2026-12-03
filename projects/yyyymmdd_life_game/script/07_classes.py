"""13 ページ: example のクラス構成を、計算・画像化・表示・設定の役割ごとに描く。

矢印は「使う側」から「使われる側」へ向ける。
"""
from dot_render import render

ACCENT = '"#ffd54f"'

BODY = f"""
  LifeGame [label="LifeGame\n盤面の計算（numpy）", color={ACCENT}, fontcolor={ACCENT}];
  LifeGameImage [label="LifeGameImage\n盤面を画像に変換（Pillow）", color={ACCENT}, fontcolor={ACCENT}];
  FrameLifeGame [label="FrameLifeGame\n一定間隔で更新・表示（tkinter）", color={ACCENT}, fontcolor={ACCENT}];
  LifeGameGUI [label="LifeGameGUI\n設定画面"];
  TkWidget [label="TkWidget の部品\n色・規則・境界などの入力"];

  LifeGame -> LifeGameImage [label="  継承", dir=back, arrowtail=empty];
  LifeGameImage -> FrameLifeGame [label="  保持", dir=back];
  FrameLifeGame -> LifeGameGUI [label="  生成", dir=back];
  LifeGameGUI -> TkWidget [label="配置"];
  {{ rank=same; LifeGameGUI; TkWidget; }}
"""


def main() -> None:
    render(BODY, "07_classes.png", rankdir="TB")


if __name__ == "__main__":
    main()
