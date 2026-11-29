from pathlib import Path

import pygame

from game.settings import TILE_SIZE, ENEMY_SIZE
from game.tiles import Platform
from game.enemy import Enemy, StrongEnemy
from game.portal import Portal

from game.collectibles import Mushroom
from game.settings import TILE_SIZE, ENEMY_SIZE, MUSHROOM_SIZE

class Level:
    """Загрузка карты и создание объектов уровня."""

    ALLOWED_SYMBOLS = {"#", ".", "P", "E", "S", "M", "F"}

    def __init__(self):
        self.platforms = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()
        self.mushrooms = pygame.sprite.Group()
        self.portal = None
        self.player_start = None
        self.total_enemies = 0
        self.width = 0
        self.height = 0

    def load(self, path):
        """Загружает карту из текстового файла."""

        path = Path(path)

        if not path.is_file():
            raise FileNotFoundError(f"Файл уровня не найден: {path}")

        rows = [
            line.strip()
            for line in path.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]

        if not rows:
            raise ValueError("Карта уровня пустая")

        self.width = len(rows[0])
        self.height = len(rows)

        if any(len(row) != self.width for row in rows):
            raise ValueError("Все строки карты должны иметь одинаковую длину")

        unknown_symbols = {
            symbol
            for row in rows
            for symbol in row
            if symbol not in self.ALLOWED_SYMBOLS
        }

        if unknown_symbols:
            raise ValueError(
                f"Неизвестные символы на карте: {unknown_symbols}"
            )

        player_positions = [
            (column, row)
            for row, line in enumerate(rows)
            for column, symbol in enumerate(line)
            if symbol == "P"
        ]

        if len(player_positions) != 1:
            raise ValueError("На карте должна быть ровно одна точка появления игрока")

        self.platforms.empty()
        self.enemies.empty()
        self.mushrooms.empty()
        self.portal = None

        portal_positions = []

        for row, line in enumerate(rows):
            for column, symbol in enumerate(line):
                x = column * TILE_SIZE
                y = row * TILE_SIZE

                if symbol == "#":
                    # трава там, где над клеткой пусто
                    grass = row > 0 and rows[row - 1][column] != "#"
                    self.platforms.add(Platform(x, y, grass))

                elif symbol == "E":
                    enemy_y = y + TILE_SIZE - ENEMY_SIZE[1]
                    self.enemies.add(Enemy(x, enemy_y))

                elif symbol == "S":
                    enemy_y = y + TILE_SIZE - ENEMY_SIZE[1]
                    self.enemies.add(StrongEnemy(x, enemy_y))

                elif symbol == "M":
                    mushroom_x = x + (TILE_SIZE - MUSHROOM_SIZE[0]) // 2
                    mushroom_y = y + (TILE_SIZE - MUSHROOM_SIZE[1]) // 2
                    self.mushrooms.add(Mushroom(mushroom_x, mushroom_y))

                elif symbol == "F":
                    portal_positions.append((x, y))

        if len(portal_positions) != 1:
            raise ValueError("На карте должен быть ровно один портал F")
        portal_x, portal_y = portal_positions[0]
        self.portal = Portal(portal_x, portal_y + TILE_SIZE)

        self.total_enemies = len(self.enemies)
        if self.total_enemies == 0:
            raise ValueError("На карте должен быть хотя бы один враг")

        column, row = player_positions[0]
        self.player_start = (
            column * TILE_SIZE,
            row * TILE_SIZE
        )