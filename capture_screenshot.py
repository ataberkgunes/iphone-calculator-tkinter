import tkinter as tk
from PIL import ImageGrab
from calculator import CalculatorApp

root = tk.Tk()
app = CalculatorApp(root)
root.geometry("360x480+20+20")
for key in ("1", "2", "*", "8", "="):
    app.press(key)
root.update_idletasks()
root.update()
assert app.display.get() == "96"
x, y = root.winfo_rootx(), root.winfo_rooty()
image = ImageGrab.grab(bbox=(x, y, x + root.winfo_width(), y + root.winfo_height()))
assert image.getbbox() and len(image.getcolors(1000000)) > 10
image.save("docs/screenshot.png")
root.destroy()
