import sys

import pygame

from game.stats import Stats
from game.settings import (WIDTH, HEIGHT, FPS,
                           TITLE, BACKGROUND, WHITE,
                           BASE_DIR, TILE_SIZE, SHOOT_COOLDOWN,
                           DAMAGE_COOLDOWN, FALL_LIMIT)
from game.states import GameState
from game.player import Player
from game.level import Level
from game.camera import Camera
from game.ui.rules_popup import RulesPopup
from game.ui.result_popup import ResultPopup

from game.ui.hud import HUD

class Game:
    """Главный класс: окно, игровой цикл, смена состояний."""

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption(TITLE)

        # Загрузка фонового изображения
        background_path = BASE_DIR / "assets" / "images" / "background.png"
        self.background = pygame.image.load(str(background_path)).convert()
        self.background = pygame.transform.scale(
            self.background, (WIDTH, HEIGHT)
        )

        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 48)

        self.running = True
        self.state = GameState.RULES

        self.rules_popup = RulesPopup()

        # Загрузка уровня
        self.level = Level()
        self.level.load(BASE_DIR / "levels" / "level1.txt")

        self.stats = Stats()
        self.hud = HUD()

        # Загрузка игрока в точке Р
        self.player = Player(*self.level.player_start)

        self.projectiles = pygame.sprite.Group()
        self.last_shot_time = 0
        self.last_damage_time = None

        # Создаём камеру
        self.camera = Camera(self.level.width * TILE_SIZE, self.level.height * TILE_SIZE)


    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            elif (self.state == GameState.RULES and self.rules_popup.handle_event(event)):
                self.state = GameState.PLAYING
                self.stats.start_timer()

            elif self.state == GameState.RESULT and self.result_popup.handle_event(event):
                pygame.quit()
                sys.exit()

            # ВРЕМЕННО: цифры 1-3 переключают состояния для проверки.
            # Удалим, когда появятся настоящие кнопки.
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    self.state = GameState.RULES
                elif event.key == pygame.K_2:
                    self.state = GameState.PLAYING
                elif event.key == pygame.K_3:
                    self.state = GameState.RESULT
                elif event.key == pygame.K_SPACE and self.state == GameState.PLAYING:
                    current_time = pygame.time.get_ticks()

                    if current_time - self.last_shot_time >= SHOOT_COOLDOWN:
                        projectile = self.player.shoot()
                        self.projectiles.add(projectile)
                        self.last_shot_time = current_time

    def update(self):
        if self.state == GameState.PLAYING:
            self.player.update_blinking()
            self.player.update(self.level.platforms)
            if self.player.rect.top > FALL_LIMIT:
                self.stats.lose_life()
                self.player.start_blinking()
                self.last_damage_time = pygame.time.get_ticks()
                self.player.respawn()

            if self.stats.lives <= 0:
                self.stats.stop_timer()
                self.result_popup = ResultPopup(self.stats, victory=False)
                self.state = GameState.RESULT
                return

            collected = pygame.sprite.spritecollide(
                self.player, self.level.mushrooms, True
            )
            for _ in collected:
                self.stats.add_mushroom()
            self.level.enemies.update(self.level.platforms)

            # Обновление снарядов
            self.projectiles.update()

            # Сначала проверяем попадания по врагам
            hits = pygame.sprite.groupcollide(
                self.projectiles, self.level.enemies, True, False
            )

            for projectile, enemies_hit in hits.items():
                if enemies_hit[0].take_hit():
                    self.stats.add_kill()

            # Затем проверяем столкновения с платформами
            pygame.sprite.groupcollide(
                self.projectiles, self.level.platforms, True, False
            )

            # Столкновение игрока с врагами
            current_time = pygame.time.get_ticks()

            if pygame.sprite.spritecollide(self.player, self.level.enemies, False):
                if (
                    self.last_damage_time is None or current_time - self.last_damage_time >= DAMAGE_COOLDOWN
                ):
                    self.stats.lose_life()
                    self.player.start_blinking()
                    self.last_damage_time = current_time

                    if self.stats.lives <= 0:
                        self.stats.stop_timer()
                        self.result_popup = ResultPopup(self.stats, victory=False)
                        self.state = GameState.RESULT
                        return

            self.camera.update(self.player)

            if (
                    self.stats.all_enemies_dead(self.level.total_enemies)
                    and self.level.portal is not None
                    and pygame.sprite.collide_rect(self.player, self.level.portal)
            ):
                self.stats.stop_timer()
                self.result_popup = ResultPopup(self.stats, victory=True)
                self.state = GameState.RESULT


    def draw(self):
        self.screen.blit(self.background, (0, 0))

        if self.state == GameState.RULES:
            self.rules_popup.draw(self.screen)
        elif self.state == GameState.RESULT:
            self.result_popup.draw(self.screen)
        elif self.state == GameState.PLAYING:
            for platform in self.level.platforms:
                self.screen.blit(platform.image, self.camera.apply(platform))

            for mushroom in self.level.mushrooms:
                self.screen.blit(mushroom.image, self.camera.apply(mushroom))

            for enemy in self.level.enemies:
                self.screen.blit(enemy.image, self.camera.apply(enemy))

            if self.level.portal is not None and self.stats.all_enemies_dead(
                    self.level.total_enemies
            ):
                self.screen.blit(
                    self.level.portal.image,
                    self.camera.apply(self.level.portal)
                    )

            for projectile in self.projectiles:
                self.screen.blit(projectile.image, self.camera.apply(projectile))

            if self.player.visible:
                self.screen.blit(self.player.image, self.camera.apply(self.player))
            self.hud.draw(self.screen, self.stats, self.level.total_enemies)

        text = self.font.render(self.state.name, True, WHITE)
        self.screen.blit(text, (20, 20))
        pygame.display.flip()

    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        pygame.quit()
        sys.exit()
