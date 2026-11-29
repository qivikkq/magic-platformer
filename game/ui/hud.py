import pygame

from game.settings import (
    WIDTH, UI_TEXT_COLOR, UI_SHADOW_COLOR,
    UI_PANEL_COLOR, UI_BORDER_COLOR,
    TEXT_FONT_PATH, HUD_FONT_SIZE, HUD_MARGIN,
    BASE_DIR,
)


class HUD:
    """Панель статистики во время игры."""

    def __init__(self):
        self.font = pygame.font.Font(
            str(TEXT_FONT_PATH), HUD_FONT_SIZE
        )

        # Загружаем иконки
        mushroom_path = (
            BASE_DIR / "assets" / "images" / "items" / "mushroom.png"
        )
        enemy_path = (
            BASE_DIR / "assets" / "images" / "enemies" / "enemy.png"
        )

        heart_path = (
                BASE_DIR / "assets" / "images" / "items" / "heart.png"
        )

        self.mushroom_image = pygame.image.load(
            str(mushroom_path)
        ).convert_alpha()

        self.enemy_image = pygame.image.load(
            str(enemy_path)
        ).convert_alpha()

        self.heart_image = pygame.image.load(
            str(heart_path)
        ).convert_alpha()

        self.mushroom_image = pygame.transform.scale(
            self.mushroom_image, (26, 26)
        )
        self.enemy_image = pygame.transform.scale(
            self.enemy_image, (26, 26)
        )

        self.heart_image = pygame.transform.scale(
            self.heart_image, (30, 30)
        )

        self.panel_width = 270
        self.panel_height = 130

    # Цвета интерфейса
    UI_TEXT_COLOR = (240, 240, 230)
    UI_PANEL_COLOR = (20, 45, 37)
    UI_BORDER_COLOR = (66, 107, 80)
    UI_BUTTON_COLOR = (32, 61, 48)
    UI_BUTTON_HOVER_COLOR = (55, 91, 65)
    UI_SHADOW_COLOR = (8, 20, 15)

    def draw_hearts(self, screen, lives):
        """Отображает жизни с помощью изображения сердца."""

        start_x = WIDTH - HUD_MARGIN - self.panel_width + 48
        start_y = HUD_MARGIN + 10

        for number in range(3):
            heart = self.heart_image.copy()

            if number >= lives:
                heart.fill(
                    (90, 100, 95, 255),
                    special_flags=pygame.BLEND_RGBA_MULT
                )

            screen.blit(
                heart,
                (start_x + number * 38, start_y)
            )


    def draw(self, screen, stats, total_enemies):
        # Координаты панели
        x = WIDTH - HUD_MARGIN - self.panel_width
        y = HUD_MARGIN

        panel_rect = pygame.Rect(
            x, y, self.panel_width, self.panel_height
        )

        # Тень
        shadow_rect = panel_rect.move(4, 4)
        pygame.draw.rect(
            screen, UI_SHADOW_COLOR, shadow_rect
        )

        # Фон и рамка
        pygame.draw.rect(
            screen, UI_PANEL_COLOR, panel_rect
        )
        pygame.draw.rect(
            screen, UI_BORDER_COLOR, panel_rect, 3
        )

        # Жизни — только сердечки
        self.draw_hearts(screen, stats.lives)

        # Грибы
        screen.blit(
            self.mushroom_image, (x + 12, y + 53)
        )
        mushroom_text = self.font.render(
            f"Грибы: {stats.mushrooms}",
            True, UI_TEXT_COLOR
        )
        screen.blit(mushroom_text, (x + 48, y + 53))

        # Враги
        screen.blit(
            self.enemy_image, (x + 12, y + 91)
        )
        enemy_text = self.font.render(
            f"Враги: {stats.kills}/{total_enemies}",
            True, UI_TEXT_COLOR
        )
        screen.blit(enemy_text, (x + 48, y + 91))