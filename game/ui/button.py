import pygame
from game.settings import (UI_BUTTON_COLOR,
                           UI_BUTTON_HOVER_COLOR,
                           UI_TEXT_COLOR,
                           BUTTON_FONT_SIZE,
                           TEXT_FONT_PATH,
                           BASE_DIR
                           )

class Button:
    def __init__(self, rect, text):
        self.rect = rect
        self.text = text
        button_path = (
                BASE_DIR / "assets" / "images" / "ui" / "button.png"
        )

        self.image = pygame.image.load(
            str(button_path)
        ).convert_alpha()

        self.image = pygame.transform.scale(
            self.image, self.rect.size
        )
        self.font = pygame.font.Font(str(TEXT_FONT_PATH), BUTTON_FONT_SIZE)
        self.hovered = False

    def draw(self, screen):
        color = UI_BUTTON_HOVER_COLOR if self.hovered else UI_BUTTON_COLOR

        if self.hovered:
            highlighted_image = self.image.copy()
            highlighted_image.fill(
                (20, 20, 20, 0),
                special_flags=pygame.BLEND_RGBA_ADD
            )
            screen.blit(highlighted_image, self.rect)
        else:
            screen.blit(self.image, self.rect)

        text_surface = self.font.render(self.text, True, UI_TEXT_COLOR)

        text_rect = text_surface.get_rect(center=self.rect.center)

        screen.blit(text_surface, text_rect)

    def update(self, mouse_pos):
        self.hovered = self.rect.collidepoint(mouse_pos)

    def is_clicked(self, event):
        return (event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.rect.collidepoint(event.pos))
