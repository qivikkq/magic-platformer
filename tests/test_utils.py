import pygame

from game.utils import load_image


def test_load_image_missing_file():
    image = load_image("нет/такого.png", (10, 10))

    assert isinstance(image, pygame.Surface)
    assert image.get_size() == (10, 10)
    assert image.get_at((0, 0)) == (255, 0, 255, 255)