import turtle

turtle.Screen().bgcolor("Light blue")
board = turtle.Turtle()

#Drawing a square
for i in range(4):
    board.forward(100)
    board.right(90)
    board.forward(100)
    board.right(90)

    board.forward(100)
    board.right(90)
    board.forward(100)
    board.right(90)

    turtle.done()