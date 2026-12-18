#Класс отрисовки: вывод лабиринта и статуса в консоль
import os
from constants import RESET
from maze import Maze
from player import Player


class Renderer:

    """Класс отрисовки: выводит лабиринт, статус уровня и подсказки в консоль."""

    def __init__(self, wall_color: str, avatar: str, avatar_color: str) -> None:

        """Функция инициализации параметров оформления карты и персонажа.

        Args:
            wall_color: ANSI-код цвета для стен лабиринта
            avatar: символ аватара игрока
            avatar_color: ANSI-код цвета для аватара игрока
        """

        self.wall_color = wall_color
        self.avatar = avatar
        self.avatar_color = avatar_color


    def clear(self) -> None:

        """Функция очистки экрана консоли с учётом операционной системы."""

        os.system("cls" if os.name == "nt" else "clear")


    def draw(self, maze: Maze, player: Player, level: int, hint: str, message: str = "") -> None:

        """Функция сбора текущего кадра игры и вывод его в терминал.

        Args:
            maze: текущий лабиринт
            player: объект игрока с координатами и статистикой уровня
            level: номер текущего уровня
            hint: строка с подсказкой по клавишам управления
            message: необязательное сообщение об ошибке или предупреждении
        """
        self.clear()
        lines = []
        for y in range(maze.height):
            row = ""
            for x in range(maze.width):
                if (x, y) == (player.x, player.y):
                    row += f"{self.avatar_color}{self.avatar}{RESET}"
                elif (x, y) == maze.exit:
                    row += "X"
                elif maze.is_wall(x, y):
                    row += f"{self.wall_color}#{RESET}"
                else:
                    row += " "
            lines.append(row)
        lines.append(f"\nУровень: {level} | Шаги: {player.moves} | Точность: {player.accuracy}%")
        lines.append(hint)
        if message:
            lines.append(f"\033[31m{message}{RESET}")
        lines.append("-" * 40)
        print("\n".join(lines))