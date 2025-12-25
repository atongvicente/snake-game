import locale
locale.setlocale(locale.LC_ALL, "")
import curses
import time

from game.direction import Direction
from game.snake import Snake
from game.game_state import GameState

KEY_MAP = {
    curses.KEY_UP: Direction.UP,
    curses.KEY_DOWN: Direction.DOWN,
    curses.KEY_LEFT: Direction.LEFT,
    curses.KEY_RIGHT: Direction.RIGHT
}

#Color pair IDs
SNAKE_COLOR = 1
FOOD_COLOR = 2
BORDER_COLOR = 3
TEXT_COLOR = 4
PAUSE_COLOR = 5

SNAKE_CHAR = "█"
FOOD_CHAR = "●"

def _init_colors():
    if not curses.has_colors():
        return
    curses.start_color()
    curses.use_default_colors()

    curses.init_pair(SNAKE_COLOR, curses.COLOR_GREEN, -1)
    curses.init_pair(FOOD_COLOR, curses.COLOR_RED, -1)
    curses.init_pair(BORDER_COLOR, curses.COLOR_BLUE, -1)
    curses.init_pair(TEXT_COLOR, curses.COLOR_YELLOW, -1)
    curses.init_pair(PAUSE_COLOR, curses.COLOR_MAGENTA, -1)
    
def run(stdscr):
    curses.curs_set(0)
    stdscr.nodelay(True)
    stdscr.keypad(True)

    _init_colors()
    
    height, width = stdscr.getmaxyx()

    snake = Snake(height // 2, width // 2)
    game = GameState(height, width, snake)

    TICK_RATE = 0.2

    while not game.game_over:
        key = stdscr.getch()

        if key in KEY_MAP:
            snake.queue_direction(KEY_MAP[key])
        elif key == ord("p"):
            game.toogle_pause()

        game.step()    

        stdscr.clear()

        #Draw the border
        stdscr.attron(curses.color_pair(BORDER_COLOR))
        stdscr.border()
        stdscr.attroff(curses.color_pair(BORDER_COLOR))

        #Draw food
        if game.food:
            y, x = game.food
            stdscr.addstr(y, x, FOOD_CHAR, curses.color_pair(FOOD_COLOR))

        #Draw snake
        for y, x in snake.body:
            stdscr.addstr(y, x, SNAKE_CHAR, curses.color_pair(SNAKE_COLOR))

        #Draw score & pause
        score_text = f" Score: {game.score}"
        stdscr.addstr(0, 2, score_text, curses.color_pair(TEXT_COLOR))

        if game.paused:
            status = " PAUSED "
            stdscr.addstr(0, len(score_text) + 3, status, curses.color_pair(PAUSE_COLOR)) 
        
        stdscr.refresh()
        time.sleep(TICK_RATE)

    stdscr.nodelay(False)
    stdscr.addstr(height // 2, width // 2 - 5, "GAME OVER", curses.color_pair(TEXT_COLOR))
    stdscr.addstr(height // 2 + 1, width // 2 - 7, score_text)
    stdscr.getch()