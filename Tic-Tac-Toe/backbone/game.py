class Board:
    def __init__(self):
        self.field = [
            ['', '', ''],
            ['', '', ''],
            ['', '', ''],
        ]

    def make_move(self, row, col, mark):
        if not (0 <= row < 3 and 0 <= col < 3):
            raise ValueError('Координаты должны быть от 0 до 2.')
        if self.field[row][col] != '':
            raise ValueError('Клетка уже занята.')

        self.field[row][col] = mark

    def has_winning_line(self):
        matrix = self.field
        n = len(matrix)
        lines = list(matrix) + list(zip(*matrix))
        lines.append([matrix[i][i] for i in range(n)])
        lines.append([matrix[i][n - 1 - i] for i in range(n)])
        return any(line[0] != '' and len(set(line)) == 1 for line in lines)

    def is_full(self):
        return all(cell != '' for row in self.field for cell in row)


class Game:
    def __init__(self):
        self.board = Board()
        self.current_mark = 'X'
        self.status = 'in_progress'
        self.winner = None

    def play(self, row, col):
        if self.status != 'in_progress':
            raise ValueError('Партия уже закончилась.')

        self.board.make_move(row, col, self.current_mark)

        if self.board.has_winning_line():
            self.status = 'won'
            self.winner = self.current_mark
        elif self.board.is_full():
            self.status = 'draw'
        else:
            self.current_mark = 'O' if self.current_mark == 'X' else 'X'
