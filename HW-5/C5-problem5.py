from graphics import *


def logisticValue(k, x):
    return k * x * (1 - x)


def main():

    k = float(input("Enter k value: "))
    x = float(input("Enter starting x value: "))
    n = int(input("Enter number of iterations: "))

    win = GraphWin("Logistic Function", 600, 400)

    for i in range(n):

        x = logisticValue(k, x)

        px = 50 + i * 10

        py = 350 - (x * 300)

        point = Circle(Point(px, py), 2)

        point.draw(win)

    print("Click window to close.")

    win.getMouse()

    win.close()


main()