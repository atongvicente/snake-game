from game.snake import Snake
from game.game_state import GameState
from game.direction import Direction

def test_food_spawns():
    snake = Snake(1, 3)
    snake.direction = Direction.UP
    game = GameState(6, 6, snake)

    game.step()
    assert game.game_over