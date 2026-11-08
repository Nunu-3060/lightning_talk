"""14 ページ: 盤面の配列が、画面に表示されるまでの変換の流れを描く。"""
from dot_render import render

BODY = """
  lattice [label="盤面\n0・1 の配列"];
  rgb [label="image_np()\n色の配列"];
  pil [label="image_pil()\nPillow の画像"];
  tk [label="image_tk()\nPhotoImage"];
  label [label="ttk.Label\nに表示"];

  lattice -> rgb [label="色に\n置換"];
  rgb -> pil [label="拡大\nNEAREST"];
  pil -> tk;
  tk -> label;
"""


def main() -> None:
    render(BODY, "08_image_flow.png", rankdir="LR")


if __name__ == "__main__":
    main()
