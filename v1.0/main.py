import tkinter as tk
from main_window import HistoryPalace
from engine.file_manager import HPFiles
import json

window = tk.Tk()

with open("memory/config.json", "r") as f:
    preferences = json.load(f)
with open("memory/themes.json", "r") as f:
    themes = json.load(f)

theme = preferences["theme"]


main_app = HistoryPalace(window, preferences, themes[preferences["theme"]])
file_manager = HPFiles()

window.mainloop()