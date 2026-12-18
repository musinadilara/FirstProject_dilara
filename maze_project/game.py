#Класс игры: меню, настройки, статистика и игровой цикл
import os
from constants import AVATARS, COLOURS, RESET, DEFAULT_CONTROLS, BASE_WIDTH, BASE_HEIGHT
from input_utils import read_key
from maze import Maze
from player import Player
from renderer import Renderer


class Game:

    """Класс игры: управляет меню, настройками, статистикой и циклами уровней."""

    def __init__(self) -> None:

        """Функция инициализации настройки по умолчанию и общей статистики."""

        self.running = True
        self.wall_color_key = "1"
        self.avatar_key = "1"
        self.avatar_color_key = "1"
        self.controls = dict(DEFAULT_CONTROLS)
        self.level = 1
        self.wins = 0
        self.total_moves = 0
        self.total_fails = 0


    def show_menu(self) -> None:

        """Функция вывода главного меню игры и текущего значения настроек."""

        self.clear()
        print("=" * 40, "\n        ЛАБИРИНТ — МЕНЮ\n", "=" * 40, sep="")
        print(f"1. Играть (уровень {self.level})")
        print(f"2. Цвет стен ({COLOURS[self.wall_color_key][0]})")
        print(f"3. Аватар ({AVATARS[self.avatar_key]})")
        print(f"4. Цвет аватара ({COLOURS[self.avatar_color_key][0]})")
        print("5. Настроить управление")
        print("6. Статистика")
        print("0. Выход")


    def run(self) -> None:

        """Функция запуска главного цикла меню до выбора выхода из программы."""

        while self.running:
            self.show_menu()
            choice = input("Выбор: ").strip()
            match choice:
                case "1":
                    self.play()
                case "2":
                    self.change_wall_color()
                case "3":
                    self.change_avatar()
                case "4":
                    self.change_avatar_color()
                case "5":
                    self.change_controls()
                case "6":
                    self.show_stats()
                case "0":
                    self.stop()
                case _:
                    print("Неизвестная команда.")
                    input("Нажмите Enter, чтобы продолжить...")


    def clear(self) -> None:

        """Функция очистки экрана консоли с учётом операционной системы."""

        os.system("cls" if os.name == "nt" else "clear")


    def stop(self) -> None:

        """Функция остановки главного цикла приложения."""

        self.running = False


    def _pick_colour(self) -> str | None:

        """Функция, которая показывает список цветов и возвращает выбранный ключ или None.

        Returns:
            Строковый ключ цвета из COLOURS или None при некорректном вводе.
        """

        for k, (name, code) in COLOURS.items():
            print(f"  {k}. {code}#{RESET} {name}")
        key = input("Выбор: ").strip()
        if key not in COLOURS:
            print("Неверный выбор цвета.")
            input("Нажмите Enter, чтобы продолжить...")
            return None
        return key


    def change_wall_color(self) -> None:

        """Функция обновления выбранного цвета стен лабиринта."""

        key = self._pick_colour()
        if key:
            self.wall_color_key = key


    def change_avatar_color(self) -> None:

        """Функция обновления выбранного цвета аватара."""

        key = self._pick_colour()
        if key:
            self.avatar_color_key = key


    def change_avatar(self) -> None:

        """Функция выбора символа аватара из доступных вариантов."""

        for k, a in AVATARS.items():
            print(f"  {k}. {a}")
        key = input("Выбор: ").strip()
        if key in AVATARS:
            self.avatar_key = key
        else:
            print("Неверный выбор аватара.")
            input("Нажмите Enter, чтобы продолжить...")


    def change_controls(self) -> None:

        """Функция, которая позволяет задать новые клавиши для действий из словаря управления."""

        for a in self.controls:
            print(f"  {a} ({self.controls[a]}): нажмите клавишу...")
            new = read_key()
            if not new:
                continue
            if new in self.controls.values() and new != self.controls[a]:
                print("Клавиша уже занята!")
                input("Нажмите Enter, чтобы продолжить...")
                continue
            self.controls[a] = new


    def show_stats(self) -> None:

        """Функция вывода сводной статистики игрока за текущую сессию."""

        self.clear()
        total = self.total_moves + self.total_fails
        accuracy = round(self.total_moves / total * 100, 1) if total else 100.0
        print(f"Уровень: {self.level}")
        print(f"Пройдено лабиринтов: {self.wins}")
        print(f"Результативных шагов: {self.total_moves}")
        print(f"Ударов в стену: {self.total_fails}")
        print(f"Общая точность: {accuracy}%")
        input("Нажмите любую клавишу...")


    def play(self) -> None:

        """Функция запуска игрового цикла одного уровня лабиринта."""

        w, h = BASE_WIDTH + (self.level - 1) * 2, BASE_HEIGHT + (self.level - 1) * 2
        maze = Maze(w, h)
        player = Player(maze)
        rnd = Renderer(
            COLOURS[self.wall_color_key][1],
            AVATARS[self.avatar_key],
            COLOURS[self.avatar_color_key][1],
        )
        c = self.controls
        hint = (
            f"Управление: up - {c['up']} | left - {c['left']} | "
            f"down - {c['down']} | right - {c['right']} | quit - {c['quit']}"
        )
        directions = {
            c["up"]: (0, -1),
            c["down"]: (0, 1),
            c["left"]: (-1, 0),
            c["right"]: (1, 0),
        }

        message = ""
        while True:
            rnd.draw(maze, player, self.level, hint, message)
            message = ""

            if player.at_exit():
                self.level += 1
                self.wins += 1
                self.total_moves += player.moves
                self.total_fails += player.fails
                rnd.clear()
                print("\n             ПОЗДРАВЛЯЕМ!               \n")
                print(f"  Уровень пройден за {player.moves} шагов! Точность: {player.accuracy}%")
                print(f"  Следующий лабиринт: {w + 2}×{h + 2}")
                input("Нажмите Enter для продолжения...")
                return

            key = read_key()
            if key == c["quit"]:
                return
            if key in directions:
                if not player.move(*directions[key]):
                    message = "Такой ход невозможен - там стена!"
            else:
                message = f"Вы нажали не на ту кнопку: «{key}». Используйте подсказку ниже."