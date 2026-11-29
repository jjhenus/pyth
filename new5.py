grid = []

displaygrid = []

curlist = []

inbound = None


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


def showgrid():
    for x in displaygrid:
        dispip = ""
        for i in x:
            dispip = dispip + i
        print(dispip)


def inbounds(rpos, cpos):
    try:
        print(grid[rpos][cpos])
        return True

    except IndexError:
        print("Not valid")
        return False


def checkneighbour():
    rpos = int(input("row: ")) - 1
    cpos = int(input("column: ")) - 1

    if inbounds(rpos, cpos):
        print("YES")
    else:
        print("NO")


def life():
    creategrid()
    checkneighbour()

    for x in grid:
        templist = []
        for i in x:
            if i == 1:
                templist.append("#")
            if i == 0:
                templist.append(".")

        displaygrid.append(templist)
    showgrid()


life()
