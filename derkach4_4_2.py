import turtle

turtle.tracer(0, 0)

turtle.hideturtle()


class Figure:
    def __init__(self):
        self.x = 0
        self.y = 0
        self.visible = False
        self.color = 'black'

    def setPosition(self, x, y):
        self.x = x
        self.y = y

    def show(self):
        if not self.visible:
            self.visible = True
            self.draw(self.color)
            turtle.update()

    def hide(self):
        if self.visible:
            self.visible = False
            self.draw('white')
            turtle.update()

    def draw(self, color):
        raise NotImplementedError("Цей метод має бути замінений підкласами")


class Cross(Figure):
    def __init__(self):
        super().__init__()

        self.color = 'lightskyblue'

    def draw(self, color):
        turtle.pensize(5)
        turtle.color(color)
        size = 30

        turtle.penup()
        turtle.goto(self.x - size, self.y + size)
        turtle.pendown()
        turtle.goto(self.x + size, self.y - size)


        turtle.penup()
        turtle.goto(self.x + size, self.y + size)
        turtle.pendown()
        turtle.goto(self.x - size, self.y - size)


class Nought(Figure):
    def __init__(self):
        super().__init__()

        self.color = 'pink'

    def draw(self, color):
        turtle.pensize(5)
        turtle.color(color)
        radius = 30

        turtle.penup()

        turtle.goto(self.x, self.y - radius)
        turtle.pendown()
        turtle.setheading(0)
        turtle.circle(radius)


class Board:
    def __init__(self):
        self.grid_size = 3
        self.cell_size = 100
        self.board = [['' for _ in range(self.grid_size)] for _ in range(self.grid_size)]

        turtle.hideturtle()
        self.draw_board()
        self.turn = 'X'

    def draw_board(self):
        turtle.speed(0)
        turtle.pensize(3)
        turtle.color('black')
        offset = self.cell_size * self.grid_size / 2


        for i in range(self.grid_size + 1):
            turtle.penup()
            turtle.goto(-offset, i * self.cell_size - offset)
            turtle.pendown()
            turtle.setheading(0)
            turtle.forward(self.cell_size * self.grid_size)

        for i in range(self.grid_size + 1):
            turtle.penup()
            turtle.goto(i * self.cell_size - offset, offset)
            turtle.pendown()
            turtle.setheading(270)
            turtle.forward(self.cell_size * self.grid_size)
        turtle.update()

    def mark(self, row, col):
        if self.board[row][col] == '':
            marker = Cross() if self.turn == 'X' else Nought()
            self.board[row][col] = marker
            x, y = self.get_cell_center(row, col)
            marker.setPosition(x, y)
            marker.show()
            return True
        return False

    def handle_click(self, x, y):
        offset = self.cell_size * self.grid_size / 2
        col = int((x + offset) // self.cell_size)
        row = int((offset - y) // self.cell_size)

        if 0 <= row < self.grid_size and 0 <= col < self.grid_size:
            if self.mark(row, col):
                self.turn = 'O' if self.turn == 'X' else 'X'

    def get_cell_center(self, row, col):
        offset = self.cell_size * self.grid_size / 2
        x = -offset + col * self.cell_size + self.cell_size / 2
        y = offset - row * self.cell_size - self.cell_size / 2
        return x, y

    def start_game(self):
        turtle.title("Хрестики-Нулики")
        turtle.onscreenclick(self.handle_click)
        turtle.listen()
        turtle.mainloop()


if __name__ == "__main__":
    board = Board()
    board.start_game()