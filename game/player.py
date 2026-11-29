import pygame

from game.settings import (
    PLAYER_SIZE, PLAYER_COLOR, PLAYER_SPEED,
    GRAVITY, JUMP_SPEED, MAX_FALL_SPEED, FALL_LIMIT,
    DAMAGE_COOLDOWN, BLINK_INTERVAL
)
from game.projectile import Projectile

from game.utils import load_image


class Player(pygame.sprite.Sprite):
    """Героиня: движение, гравитация, прыжок, столкновения с платформами."""

    def __init__(self, x, y):
        super().__init__()
        self.image_right = load_image("images/player/idle.png", PLAYER_SIZE, PLAYER_COLOR)
        self.image_left = pygame.transform.flip(self.image_right, True, False)
        self.image = self.image_right
        self.rect = self.image.get_rect(topleft=(x, y))
        self.start_pos = (x, y)
        self.vel_x = 0
        self.vel_y = 0
        self.on_ground = False
        self.facing = "right"   # куда смотрит: "right" или "left"
        self.is_blinking = False
        self.blink_start_time = 0
        self.last_blink_time = 0
        self.visible = True

    def shoot(self):
        """Создаёт магический снаряд в направлении взгляда героя"""

        direction = 1 if self.facing == "right" else -1

        x = self.rect.right if direction > 0 else self.rect.left
        y = self.rect.centery

        return Projectile(x, y, direction)

    def start_blinking(self):
        """Запускает мигание героини после получения урона."""
        current_time = pygame.time.get_ticks()

        self.is_blinking = True
        self.blink_start_time = current_time
        self.last_blink_time = current_time
        self.visible = False

    def update_blinking(self):
        """Обновляет видимость героини во время мигания."""
        if not self.is_blinking:
            return

        current_time = pygame.time.get_ticks()

        if current_time - self.blink_start_time >= DAMAGE_COOLDOWN:
            self.is_blinking = False
            self.visible = True
            return

        if current_time - self.last_blink_time >= BLINK_INTERVAL:
            self.visible = not self.visible
            self.last_blink_time = current_time


    def handle_input(self):
        keys = pygame.key.get_pressed()
        self.vel_x = 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.vel_x = -PLAYER_SPEED
            self.facing = "left"
            self.image = self.image_left
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.vel_x = PLAYER_SPEED
            self.facing = "right"
            self.image = self.image_right
        if (keys[pygame.K_UP] or keys[pygame.K_w]) and self.on_ground:
            self.jump()

    def jump(self):
        self.vel_y = JUMP_SPEED
        self.on_ground = False

    def move_and_collide(self, platforms):
        # 1. Двигаем по X и разбираемся со стенами
        self.rect.x += self.vel_x
        for platform in pygame.sprite.spritecollide(self, platforms, False):
            if self.vel_x > 0:
                self.rect.right = platform.rect.left
            elif self.vel_x < 0:
                self.rect.left = platform.rect.right

        # 2. Гравитация и движение по Y
        self.vel_y = min(self.vel_y + GRAVITY, MAX_FALL_SPEED)
        self.rect.y += self.vel_y
        self.on_ground = False
        for platform in pygame.sprite.spritecollide(self, platforms, False):
            if self.vel_y > 0:            # падаем на платформу
                self.rect.bottom = platform.rect.top
                self.on_ground = True
            elif self.vel_y < 0:          # ударились головой
                self.rect.top = platform.rect.bottom
            self.vel_y = 0

    def respawn(self):
        self.rect.topleft = self.start_pos
        self.vel_x = 0
        self.vel_y = 0

    def update(self, platforms):
        self.handle_input()
        self.move_and_collide(platforms)