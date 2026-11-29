grid = []

displaygrid = [
    [],
    [],
    [],
]


def creategrid():

    rows = int(input("How many rows: "))
    cells = int(input("How many cells: "))
    emptygrid = grid.copy()

    while cells > 0:
        emptygrid.append(0)
        cells = cells - 1
    while rows > 0:
        grid.append(emptygrid)
        rows = rows - 1
    print(grid)


def life():
    n = 0
    for x in grid:
        for i in x:
            curlist = displaygrid[n]
            if i == 1:
                curlist.append("#")
            if i == 0:
                curlist.append(".")
        n = n + 1
    showgrid()


def showgrid():
    for x in displaygrid:
        print(x[0] + x[1] + x[2])


creategrid()
