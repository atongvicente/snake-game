from game.direction import Direction

def test_opposite():
    assert Direction.opposite(Direction.UP) == Direction.DOWN
    assert Direction.opposite(Direction.LEFT) == Direction.RIGHT
    