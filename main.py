import curses
from ui.curses_ui import run

if __name__ == "__main__":
    curses.wrapper(run)