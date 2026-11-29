from game.ui.popup import Popup


class ResultPopup(Popup):
    """Окно с результатами прохождения уровня."""

    def __init__(self, stats, victory=True):
        elapsed = stats.elapsed_seconds()
        minutes = elapsed // 60
        seconds = elapsed % 60

        if victory:
            title = "Победа!"
        else:
            title = "Поражение!"

        text_lines = [
            f"Убито врагов: {stats.kills}",
            f"Собрано грибов: {stats.mushrooms}",
            f"Оставшиеся жизни: {stats.lives}",
            f"Время прохождения: {minutes:02}:{seconds:02}"
        ]
        button_text = "ВЫХОД"

        super().__init__(title, text_lines, button_text)
