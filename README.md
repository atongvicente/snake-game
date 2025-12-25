# 🐍 Snake Game (Terminal, Python)

A classic **Snake game** implemented in **Python**, running in the terminal using `curses`.

This project focuses on:
- Clean architecture
- Separation of concerns
- Testable game logic
- Smooth, time-driven gameplay
- Unicode & color rendering

---

## 🎮 Features

- 🐍 Classic Snake movement
- 🍎 Food spawning & snake growth
- 📈 Score tracking
- ⏸ Pause / Resume
- 🧱 Wall & self collision detection
- 🎨 Colored rendering with Unicode symbols
- 🧪 Unit-tested core game logic

---

## 🗂 Project Structure

snake_game/
│
├── main.py # Entry point
│
├── game/ # Core game logic (no UI dependencies)
│ ├── direction.py # Direction Enum
│ ├── snake.py # Snake behavior
│ └── game_state.py # Game rules & state
│
├── ui/ # User interface layer
│ └── curses_ui.py # Terminal rendering & input handling
│
└── tests/ # Unit tests
├── test_direction.py
├── test_snake.py
└── test_game_state.py


---

## ⌨️ Controls

| Key | Action |
|----|----|
| Arrow Keys | Move snake |
| `P` | Pause / Resume |
| Eat food | Grow & increase score |
| Hit wall / self | Game over |

---

## 🎨 Rendering

- Snake: `■`
- Food: `●`
- Colors handled via `curses` color pairs
- UTF-8 / Unicode enabled

---

## ▶️ How to Run

### 1️⃣ Create & activate environment (optional but recommended)

If using `uv`:

```bash
uv venv
source .venv/bin/activate

# Run the game

uv run main.py

#Run test

uv run pytest

All game logic is UI-independent, making tests fast and reliable.

🧠 Design Principles

- Separation of Concerns
- Game rules ≠ UI rendering
- Time-driven game loop
- Movement is not input-blocking
- Queued direction changes
- Prevents instant self-collision bugs
- Minimal global state
- Extensible architecture

🛠 Requirements

- Python 3.9+
- Unix-like terminal (macOS / Linux / WSL)
- curses (included with Python on Unix)

⚠️ Windows users should run via WSL or Windows Terminal.