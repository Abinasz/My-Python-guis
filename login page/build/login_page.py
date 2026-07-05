

from pathlib import Path
import ctypes
import sys

# from tkinter import *
# Explicit imports to satisfy Flake8
from tkinter import (
    BooleanVar,
    Button,
    Canvas,
    Checkbutton,
    Entry,
    Frame,
    Label,
    Listbox,
    PhotoImage,
    Radiobutton,
    StringVar,
    Text,
    Tk,
    ttk,
)

try:
    from PIL import Image, ImageTk
except ImportError:
    Image = None
    ImageTk = None


OUTPUT_PATH = Path(__file__).parent
ASSETS_PATH = OUTPUT_PATH / Path(r"assets\frame0")
THEME = ""
IMAGE_REFS = []


def relative_to_assets(path: str) -> Path:
    return ASSETS_PATH / Path(path)


def set_assets_path(path: str):
    global ASSETS_PATH
    ASSETS_PATH = OUTPUT_PATH / Path(path)


def load_photo_image(path: str):
    try:
        image = PhotoImage(file=path)
    except Exception:
        if Image is None or ImageTk is None:
            raise
        image = ImageTk.PhotoImage(Image.open(path))
    IMAGE_REFS.append(image)
    return image


def enable_dpi_awareness():
    if sys.platform != "win32":
        return
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except Exception:
        try:
            ctypes.windll.user32.SetProcessDPIAware()
        except Exception:
            pass


def center_window(window, width, height):
    window.update_idletasks()
    x = int((window.winfo_screenwidth() - width) / 2)
    y = int((window.winfo_screenheight() - height) / 2)
    window.geometry(f"{width}x{height}+{x}+{y}")


def create_rounded_rectangle(canvas, x1, y1, x2, y2, radius, **kwargs):
    radius = max(0, min(radius, abs(x2 - x1) / 2, abs(y2 - y1) / 2))
    if radius == 0:
        return canvas.create_rectangle(x1, y1, x2, y2, **kwargs)
    points = [
        x1 + radius, y1,
        x2 - radius, y1,
        x2, y1,
        x2, y1 + radius,
        x2, y2 - radius,
        x2, y2,
        x2 - radius, y2,
        x1 + radius, y2,
        x1, y2,
        x1, y2 - radius,
        x1, y1 + radius,
        x1, y1,
    ]
    return canvas.create_polygon(points, smooth=True, **kwargs)


class ImageButton(Label):
    def __init__(self, master=None, command=None, **kwargs):
        super().__init__(master, **kwargs)
        self._command = command
        self.configure(cursor="hand2")
        self.bind("<Button-1>", self._invoke)

    def _invoke(self, event):
        if self._command is not None:
            self._command()

    def configure(self, cnf=None, **kwargs):
        if cnf and "command" in cnf:
            cnf = dict(cnf)
            self._command = cnf.pop("command")
        if "command" in kwargs:
            self._command = kwargs.pop("command")
        return super().configure(cnf, **kwargs)

    config = configure


def apply_theme(window):
    if not THEME:
        return
    try:
        ttk.Style(window).theme_use(THEME)
    except Exception:
        pass


enable_dpi_awareness()

window = Tk()
apply_theme(window)

window.geometry("693x447")
window.configure(bg="#000000")
center_window(window, 693, 447)


canvas = Canvas(
    window,
    bg="#000000",
    height=447,
    width=693,
    bd=0,
    highlightthickness=0,
    relief="ridge"
)

canvas.place(x=0, y=0)
image_image_1 = load_photo_image(
    relative_to_assets("image_1.png"))
image_1 = canvas.create_image(
    739.0,
    223.0,
    image=image_image_1
)

canvas.create_text(
    105.0,
    28.0,
    anchor="nw",
    text="Login",
    fill="#FFFFFF",
    font=("Istok Web", 32 * -1, "normal", "roman")
)

entry_image_1 = load_photo_image(
    relative_to_assets("entry_1.png"))
entry_bg_1 = canvas.create_image(
    140.5,
    150.0,
    image=entry_image_1
)
entry_1 = Entry(
    window,
    bd=0,
    bg="#868686",
    fg="#000716",
    insertbackground="#000716",
    highlightthickness=0
)
entry_1.place(
    x=25.0,
    y=132.0,
    width=231.0,
    height=34.0
)

canvas.create_text(
    18.0,
    107.0,
    anchor="nw",
    text="Username",
    fill="#FFFFFF",
    font=("Inter", 16 * -1, "normal", "italic")
)

entry_image_2 = load_photo_image(
    relative_to_assets("entry_2.png"))
entry_bg_2 = canvas.create_image(
    140.5,
    254.0,
    image=entry_image_2
)
entry_2 = Entry(
    window,
    bd=0,
    bg="#868686",
    fg="#000716",
    insertbackground="#000716",
    highlightthickness=0
)
entry_2.place(
    x=25.0,
    y=236.0,
    width=231.0,
    height=34.0
)

canvas.create_text(
    18.0,
    210.0,
    anchor="nw",
    text="Password",
    fill="#FFFFFF",
    font=("Inter", 16 * -1, "normal", "italic")
)

button_image_1 = load_photo_image(
    relative_to_assets("button_1.png"))
button_1 = ImageButton(
    window,
    image=button_image_1,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: print("button_1 clicked"),
    relief="flat"
)
button_1.place(
    x=70.0,
    y=369.0,
    width=164.0,
    height=60.0
)

canvas.create_text(
    18.0,
    306.0,
    anchor="nw",
    text="I’m a Human",
    fill="#FFFFFF",
    font=("Istok Web", 20 * -1, "normal", "roman")
)

check_var_1 = BooleanVar(value=False)
checkbutton_1 = Checkbutton(
    window,
    text="",
    variable=check_var_1,
    bg="#000000",
    activebackground="#000000",
    borderwidth=0,
    highlightthickness=0
)
checkbutton_1.place(
    x=144.0,
    y=306.0,
    width=19.0,
    height=22.0
)
window.resizable(False, False)

if __name__ == "__main__":
    window.mainloop()
