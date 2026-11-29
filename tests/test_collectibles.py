from game.collectibles import Mushroom


def test_mushroom_position():
    mushroom = Mushroom(10, 20)
    assert mushroom.rect.topleft == (10, 20)