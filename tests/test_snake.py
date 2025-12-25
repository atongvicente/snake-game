from game.snake import Snake
from game.direction import Direction

def test_snake_grows():
    snake = Snake(5,5)
    snake.move()
    assert snake.body[0] == (5, 6)

def test_snake_can_reverse_after_move():
    snake = Snake(5, 5)

    snake.queue_direction(Direction.LEFT)
    snake.move()

    snake.queue_direction(Direction.RIGHT)
    snake.move()

    assert snake.direction == Direction.RIGHT
