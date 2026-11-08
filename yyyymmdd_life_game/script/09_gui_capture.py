"""16 ページ: example の GUI を起動し、設定画面と盤面の画面を撮影する (Windows 専用)。

画面をそのまま取り込むため、撮影中 (数秒間) は他のウィンドウを前面に出さないこと。
"""
import ctypes
import tkinter as tk

from PIL import ImageGrab

import style
from LifeGameGUI import LifeGameGUI

START_MS = 500  # 起動してから start を押すまでの時間
CAPTURE_MS = 3000  # 起動してから撮影するまでの時間
GAP = 40  # 設定画面と盤面の画面の間隔 (ピクセル)

# 盤面の色。GUI は起動のたびに色相をランダムに選ぶので、図をそろえるために固定する。
HUE = 0.12
SATURATION = 0.875
VALUE = 0.875


def capture(window: tk.Misc, name: str) -> None:
    """ウィンドウの中身 (タイトルバーを除く) を撮影して image フォルダーに保存する。"""
    x, y = window.winfo_rootx(), window.winfo_rooty()
    image = ImageGrab.grab(bbox=(x, y, x + window.winfo_width(), y + window.winfo_height()), all_screens=True)
    style.IMAGE_DIR.mkdir(exist_ok=True)
    image.save(style.IMAGE_DIR / name)


def main() -> None:
    # 高 DPI の画面で、座標と撮影範囲がずれないようにする。
    ctypes.windll.shcore.SetProcessDpiAwareness(2)

    root = tk.Tk()
    root.title("Conway's Game of Life")
    root.geometry("+50+50")
    root.attributes("-topmost", True)
    gui = LifeGameGUI(root)
    gui.pack()
    gui.color["live"].set(HUE, SATURATION, VALUE)
    gui.color["dead"].set(HUE, SATURATION, 1 - VALUE)

    def start() -> None:
        # 設定画面は、盤面の画面が開く前に撮影する。
        root.update()
        capture(root, "09_gui_settings.png")
        gui.start()
        top: tk.Toplevel = gui.top
        root.update()
        top.geometry(f"+{root.winfo_rootx() + root.winfo_width() + GAP}+50")
        top.attributes("-topmost", True)

    def shoot() -> None:
        root.update()
        capture(gui.top, "09_gui_board.png")
        # 盤面の画面を先に閉じる。設定画面を先に閉じると example 側で TclError が出る。
        gui.stop()
        root.destroy()

    root.after(START_MS, start)
    root.after(CAPTURE_MS, shoot)
    root.mainloop()


if __name__ == "__main__":
    main()
