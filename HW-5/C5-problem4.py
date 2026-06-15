from graphics import *
from math import *


def drawPolygon(n, centerX, centerY, radius):

    points = []

    angle = 360 / n

    for i in range(n):

        currentAngle = radians(i * angle)

        x = centerX + radius * cos(currentAngle)

        y = centerY + radius * sin(currentAngle)

        points.append(Point(x, y))

    poly = Polygon(points)

    return poly


def graphPolygon(win, entry):

    win.getMouse()

    sides = int(entry.getText())

    polygon = drawPolygon(sides, 250, 250, 150)

    polygon.draw(win)


def main():

    win = GraphWin("N-Gon Graph", 500, 500)

    label = Text(Point(100, 30), "Number of Sides:")
    label.draw(win)

    entry = Entry(Point(250, 30), 10)
    entry.draw(win)

    button = Rectangle(Point(350, 15), Point(450, 45))
    button.draw(win)

    buttonText = Text(Point(400, 30), "Graph")
    buttonText.draw(win)

    graphPolygon(win, entry)

    buttonText.setText("Exit")

    win.getMouse()

    win.close()


main()