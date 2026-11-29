from game.collectibles import Mushroom

import pygame
from game.collectibles import Mushroom


def test_mushroom_position():
    mushroom = Mushroom(10, 20)
    assert mushroom.rect.topleft == (10, 20)

def test_mushroom_removed_on_collect():
    player = pygame.sprite.Sprite()
    player.rect = pygame.Rect(0, 0, 30, 50)
    mushrooms = pygame.sprite.Group(Mushroom(10, 10), Mushroom(500, 500))

    collected = pygame.sprite.spritecollide(player, mushrooms, True)

    assert len(collected) == 1
    assert len(mushrooms) == 1