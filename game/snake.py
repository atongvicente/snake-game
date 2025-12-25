from collections import deque
from game.direction import Direction

class Snake:
    def __init__(self, start_y, start_x):
        self.body = deque([(start_y, start_x)])
        self.direction = Direction.RIGHT
        self.next_direction = Direction.RIGHT
        self.grow_next_move = False

    def queue_direction(self, new_direction):
        if new_direction != Direction.opposite(self.direction):
            self.next_direction = new_direction

    def move(self):
        self.direction = self.next_direction

        dy, dx = self.direction.value
        head_y, head_x = self.body[0]
        new_head = (head_y + dy, head_x + dx)

        if new_head in self.body:
            raise RuntimeError('Self Collision')

        self.body.appendleft(new_head)

        if not self.grow_next_move:
            self.body.pop()
        else:
            self.grow_next_move = False

    def grow(self):
        self.grow_next_move = True
