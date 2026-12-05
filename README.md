# History Palace

**Where every memory finds its place.**

A desktop app for writing and keeping your life as chapters. Built from scratch with Python and tkinter, with a dark theme system and a built-in text editor.

<img width="1917" height="1078" alt="main_menu" src="https://github.com/user-attachments/assets/960ec9e6-175f-483d-bfab-316f50ddef21" />
<img width="1917" height="1078" alt="enter_name_menu" src="https://github.com/user-attachments/assets/4136d683-eee2-4740-bd1b-8220e45b9c0a" />
<img width="1912" height="1078" alt="dashboard" src="https://github.com/user-attachments/assets/4906e3da-f471-406b-8dad-0225e3b43572" />
<img width="1916" height="1078" alt="text_editor_dashboard" src="https://github.com/user-attachments/assets/f38360c6-c387-487f-b92d-c81acd6a35d7" />

> **v1.0 is intentionally incomplete.** It does the core job well, and there is a lot more planned.

---

## Features

- **Chapters.** Every chapter is its own plain `.txt` file, so your writing is always yours and easy to back up
- **Built-in editor.** Write in a clean, distraction-free workspace with undo and redo
- **Sidebar dashboard.** All your chapters in one place, one click to open
- **Create, save, close, delete.** Full control over each chapter from the editor toolbar
- **12 dark themes.** Golden Emerald (the original), Catppuccin Mocha, Tokyo Night, Dracula, Nord Frost, Copper Horizon, Velvet Rose, Moss and Stone, Cosmic Indigo, Ember and Ash, Arctic Lagoon, and Obsidian Silver
- **First-time welcome.** A short setup asks what to call you, then greets you by name every time you come back
- **Fullscreen mode** and keyboard shortcuts for quick navigation

## Requirements

- **Windows** (the interface uses the Windows fonts *Terminal* and *Fixedsys*)
- **Python 3.12 or newer** (the code uses nested quotes inside f-strings, which older versions don't support)
- No extra packages needed. History Palace only uses Python's standard library (tkinter is included with the standard Python installer for Windows)

## Getting started

```bash
git clone https://github.com/FelixSagar/HistoryPalace.git
cd HistoryPalace\v1.0
python main.py
```

Run it from inside the project folder, because the app loads its files using relative paths.

## How to use

1. **Open the app.** On your first launch, press **Get Started** and enter your name (or skip it)
2. **Create a chapter.** Click **＋ New Chapter** in the sidebar and give it a name
3. **Open a chapter.** Click it in the sidebar and start writing
4. **Save your work.** Press **Ctrl+S** or click 💾. Chapters are saved manually, so save before you close
5. **Close or delete.** Use ❌ to close the chapter and 🗑️ to delete it permanently

### Keyboard shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl+S` | Save the open chapter |
| `Ctrl+M` | Go to the main menu |
| `Ctrl+D` | Go to the dashboard |
| `Ctrl+R` | Reload the dashboard |
| `Ctrl+W` | Close the app |
| `F11` | Toggle fullscreen |

## Changing the theme

Themes live in `memory/themes.json`. To switch, open `memory/config.json` and set `"theme"` to any theme name from that file:

```json
{
    "username": "user",
    "first_time": "true",
    "theme": "classic_golden_emerald_dark"
}
```

You can also add your own theme. Copy an existing entry in `themes.json`, give it a new name, and change its four colors:

| Key | Used for |
|-----|----------|
| `BG` | Main background |
| `FG` | Headings, buttons and main accent text |
| `ACCENT1` | Borders and panels |
| `ACCENT2` | Body text and the editor |

## Project structure

```
history-palace/
├── main.py                 # Entry point
├── main_window.py          # The whole interface (HistoryPalace class)
├── engine/
│   └── file_manager.py     # Creates chapter files
└── memory/
    ├── config.json         # Your name, first-time flag and chosen theme
    ├── themes.json         # All available themes
    ├── images/             # Logo and icon
    └── user/               # Your chapters (.txt files, created on first run)
```

## Roadmap

- [x] Chapter creation, editing, saving and deleting
- [x] Theme system
- [ ] Settings screen with an in-app theme switcher
- [ ] **My History** view
- [ ] More to come

## Credits

- Built by [FelixSagar](https://github.com/FelixSagar) Also known as **Lucky Sagar**
- The README.md is written mostly by AI, and History Palace has been built with 0 AI as it is a learning project.
- Several color themes are inspired by well-known palettes: [Catppuccin](https://github.com/catppuccin/catppuccin), [Tokyo Night](https://github.com/folke/tokyonight.nvim), [Dracula](https://draculatheme.com) and [Nord](https://www.nordtheme.com). The Golden Emerald theme is original

## License

Released under the [MIT License](LICENSE).
