#Класс игрока: позиция и статистика ходов
from maze import Maze


class Player:

    """Класс игрока: хранит позицию и считает удачные и неудачные ходы."""

    def __init__(self, maze: Maze) -> None:

        """Функция создания игрока на стартовой клетке выбранного лабиринта.

        Args:
            maze: объект лабиринта, по которому перемещается игрок
        """

        self.maze = maze
        self.x, self.y = maze.start
        self.moves = 0
        self.fails = 0


    def move(self, dx: int, dy: int) -> bool:

        """Функция, которая пытается сдвинуть игрока на смещение (dx, dy) и обновляет счётчики.

        Args:
            dx: смещение по горизонтали (-1 влево, 1 вправо, 0 без сдвига)
            dy: смещение по вертикали (-1 вверх, 1 вниз, 0 без сдвига)
        """

        nx, ny = self.x + dx, self.y + dy
        if self.maze.is_wall(nx, ny):
            self.fails += 1
            return False

        self.x, self.y = nx, ny
        self.moves += 1
        return True


    def at_exit(self) -> bool:

        """Функция проверки дошёл ли игрок до клетки выхода."""

        return (self.x, self.y) == self.maze.exit

    @property
    def accuracy(self) -> float:

        """Функция возврата процента результативных ходов от всех попыток сдвига.

        Returns: округлённый процент результативных ходов
        """

        total = self.moves + self.fails
        return round(self.moves / total * 100, 1) if total else 100.0