import pygame

from game.settings import (
    WIDTH, UI_TEXT_COLOR, UI_SHADOW_COLOR,
    TEXT_FONT_PATH, HUD_FONT_SIZE, HUD_MARGIN,
)


class HUD:
    """Счётчики на экране во время игры: грибы и враги."""

    def __init__(self):
        self.font = pygame.font.Font(str(TEXT_FONT_PATH), HUD_FONT_SIZE)

    def draw(self, screen, stats, total_enemies):
        lines = [
            f"Жизни: {stats.lives}/3",
            f"Грибы: {stats.mushrooms}",
            f"Враги: {stats.kills}/{total_enemies}",
        ]
        y = HUD_MARGIN
        for line in lines:
            shadow = self.font.render(line, True, UI_SHADOW_COLOR)
            text = self.font.render(line, True, UI_TEXT_COLOR)
            x = WIDTH - HUD_MARGIN - text.get_width()   # прижимаем к правому краю
            screen.blit(shadow, (x + 2, y + 2))
            screen.blit(text, (x, y))
            y += text.get_height() + 4