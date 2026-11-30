grid = []

displaygrid = []

curlist = []

inbound = None


def creategrid():
    global rows
    global cells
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

def checkalive(rpos, cpos):
    if inbounds(rpos, cpos):
        return grid[rpos][cpos] == 1

def checkneighbour():
    rpos = int(input("row: ")) - 1
    cpos = int(input("column: ")) - 1

    global aliven
    aliven = 0

    r1 = rpos - 1
    c1 = cpos

    r2 = rpos
    c2 = cpos - 1

    r3 = rpos
    c3 = cpos + 1

    r4 = rpos + 1
    c4 = cpos

    if checkalive(r1, c1):
        aliven = aliven + 1

    if checkalive(r2, c2):
        aliven = aliven + 1

    if checkalive(r3, c3):
        aliven = aliven + 1

    if checkalive(r4, c4):
        aliven = aliven + 1

    return aliven

def newgen():
    for x in grid:
        templist = []
        for i in x:


        if checkalive(rpos, cpos) != 0:
            if aliven < 2:
                return
            # die
            if aliven in [2, 3]:
                return
            # lives
            if aliven > 3:
                return
            # die
        else:
            if aliven == 3:
                return
            # born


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
