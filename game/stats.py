import time


class Stats:
    """Статистика прохождения уровня."""

    def __init__(self):
        self.kills = 0
        self.mushrooms = 0
        self._start_time = None
        self._elapsed = 0

    def start_timer(self):
        """Запускает таймер прохождения уровня."""
        self._start_time = time.monotonic()
        self._elapsed = 0

    def stop_timer(self):
        """Останавливает таймер и запоминает прошедшее время."""
        if self._start_time is not None:
            self._elapsed = time.monotonic() - self._start_time
            self._start_time = None

    def add_kill(self):
        """Добавляет одного убитого врага."""
        self.kills += 1

    def add_mushroom(self):
        """Добавляет один собранный гриб."""
        self.mushrooms += 1

    def all_enemies_dead(self, total):
        """Проверяет, уничтожены ли все враги."""
        return self.kills >= total

    def elapsed_seconds(self):
        """Возвращает время прохождения в секундах."""
        if self._start_time is not None:
            return int(time.monotonic() - self._start_time)

        return int(self._elapsed)

