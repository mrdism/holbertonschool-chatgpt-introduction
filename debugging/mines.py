#!/usr/bin/python3
import random
import os


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


class Minesweeper:
    def __init__(self, width=10, height=10, mines=10):
        if width <= 0 or height <= 0:
            raise ValueError("Invalid board dimensions.")

        if not 0 <= mines < width * height:
            raise ValueError("Invalid number of mines.")

        self.width = width
        self.height = height
        self.mine_count = mines
        self.mines = set()
        self.first_move = True
        self.revealed = [
            [False for _ in range(width)]
            for _ in range(height)
        ]

    def place_mines(self, x, y):
        safe_cell = y * self.width + x
        positions = [
            i for i in range(self.width * self.height)
            if i != safe_cell
        ]
        self.mines = set(
            random.sample(positions, self.mine_count)
        )

    def neighbors(self, x, y):
        for dx in [-1, 0, 1]:
            for dy in [-1, 0, 1]:
                if dx == 0 and dy == 0:
                    continue

                nx, ny = x + dx, y + dy

                if 0 <= nx < self.width and 0 <= ny < self.height:
                    yield nx, ny

    def print_board(self, reveal=False):
        clear_screen()

        print('   ' + ' '.join(
            f'{i:2}' for i in range(self.width)
        ))

        for y in range(self.height):
            print(f'{y:2}', end=' ')

            for x in range(self.width):
                if reveal or self.revealed[y][x]:
                    if y * self.width + x in self.mines:
                        symbol = '*'
                    else:
                        count = self.count_mines_nearby(x, y)
                        symbol = str(count) if count > 0 else ' '
                else:
                    symbol = '.'

                print(f'{symbol:>2}', end=' ')

            print()

    def count_mines_nearby(self, x, y):
        return sum(
            ny * self.width + nx in self.mines
            for nx, ny in self.neighbors(x, y)
        )

    def reveal(self, x, y):
        if not (0 <= x < self.width and 0 <= y < self.height):
            raise ValueError("Coordinates out of bounds.")

        if self.first_move:
            self.place_mines(x, y)
            self.first_move = False

        if y * self.width + x in self.mines:
            return False

        stack = [(x, y)]

        while stack:
            cx, cy = stack.pop()

            if self.revealed[cy][cx]:
                continue

            if cy * self.width + cx in self.mines:
                continue

            self.revealed[cy][cx] = True

            if self.count_mines_nearby(cx, cy) == 0:
                for nx, ny in self.neighbors(cx, cy):
                    if not self.revealed[ny][nx]:
                        stack.append((nx, ny))

        return True

    def check_win(self):
        revealed_count = sum(
            sum(row) for row in self.revealed
        )

        return revealed_count == (
            self.width * self.height - self.mine_count
        )

    def play(self):
        message = ""

        while True:
            self.print_board()

            if message:
                print(message)
                message = ""

            try:
                x = int(input("Enter x coordinate: "))
                y = int(input("Enter y coordinate: "))

                if not self.reveal(x, y):
                    self.print_board(reveal=True)
                    print("Game Over! You hit a mine.")
                    break

                if self.check_win():
                    self.print_board(reveal=True)
                    print("Congratulations! You won!")
                    break

            except ValueError:
                message = (
                    "Invalid input. Enter valid coordinates "
                    f"(x: 0-{self.width - 1}, "
                    f"y: 0-{self.height - 1})."
                )

            except (KeyboardInterrupt, EOFError):
                print("\nGame exited.")
                break


if __name__ == "__main__":
    game = Minesweeper()
    game.play()
