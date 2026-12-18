#Класс лабиринта: генерация и проверка клеток
import random

from constants import BASE_WIDTH, BASE_HEIGHT


class Maze:

    """Класс лабиринта: хранит двумерную сетку и генерирует проходы."""

    def __init__(self, w: int = BASE_WIDTH, h: int = BASE_HEIGHT) -> None:

        """Функция инициализации матрицы лабиринта и запуска генерации.

        Args:
            w: желаемая ширина лабиринта в клетках
            h: желаемая высота лабиринта в клетках
        """

        self.width = w if w % 2 else w + 1
        self.height = h if h % 2 else h + 1
        self.grid = [[True] * self.width for _ in range(self.height)]
        self._carve(1, 1)


    def _carve(self, x: int, y: int) -> None:

        """Функция прокладывания проходов алгоритмом поиска в глубину с возвратом.

        Args:
            x: текущая координата по горизонтали (столбец)
            y: текущая координата по вертикали (строка)
        """

        self.grid[y][x] = False
        dirs = [(0, -2), (0, 2), (-2, 0), (2, 0)]
        random.shuffle(dirs)
        for dx, dy in dirs:
            nx, ny = x + dx, y + dy
            if 0 < nx < self.width - 1 and 0 < ny < self.height - 1 and self.grid[ny][nx]:
                self.grid[y + dy // 2][x + dx // 2] = False
                self._carve(nx, ny)


    def is_wall(self, x: int, y: int) -> bool:

        """Функция проверки является ли клетка стеной или выходит за границы карты.

        Args:
            x: координата по горизонтали (столбец)
            y: координата по вертикали (строка)
        """

        return not (0 <= x < self.width and 0 <= y < self.height) or self.grid[y][x]

    @property
    def start(self) -> tuple[int, int]:

        """Функция возврата стартовых координат игрока в лабиринте.

        Returns: стартовые координаты
        """

        return (1, 1)

    @property
    def exit(self) -> tuple[int, int]:

        """Функция возвращения координат выхода из лабиринта.

        Returns: координаты выхода
        """

        return (self.width - 2, self.height - 2)