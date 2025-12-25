import random
from game.snake import Snake

class GameState:
    def __init__(self, height, width, snake):
        self.height = height
        self.width = width
        self.snake = snake

        self.food = None
        self.score = 0
        self.paused = False
        self.game_over = False

        self.spawn_food()
    
    def spawn_food(self):
        while True:
            y = random.randint(1, self.height -2)
            x = random.randint(1, self.width -2)
            if (y, x) not in self.snake.body:
                self.food = (y, x)
                return
    
    def toogle_pause(self):
        self.paused = not self.paused

    def step(self):
        if self.paused or self.game_over:
            return

        try:
            self.snake.move()
        except RuntimeError:
            self.game_over = True
            return

        head_y, head_x = self.snake.body[0]

        #Deal with wall collision
        if not (1 <= head_y < self.height -1 and 1 <= head_x < self.width -1):
            self.game_over = True
            return

        #Feeding the snake
        if (head_y, head_x) == self.food:
            self.snake.grow()
            self.score += 1
            self.spawn_food()    