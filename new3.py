winpos = [
    [1, 2, 3], [4, 5, 6], [7, 8, 9],   
    [1, 4, 7], [2, 5, 8], [3, 6, 9],   
    [1, 5, 9], [3, 5, 7],  
]
def tictactoe():
    efields = [" ", " ", " ", " ", " ", " ", " ", " ", " "]
    n = 0
    while " " in efields:
        player1(efields)
        player2(efields)

def displaytable(efields):
    print(efields[0] + " | " + efields[1] + " | " + efields[2])
    print(efields[3] + " | " + efields[4] + " | " + efields[5])
    print(efields[6] + " | " + efields[7] + " | " + efields[8])

def fulltable(efields):
    if " " in efields:
        pass
    else:
        print("Tie")
        quit()

def player1(efields):
    fulltable(efields)
    inp = int(input(" ")) - 1

    if inp > 9:
        player1(efields)

    else:

        if efields[inp] == " ":

            efields[inp] = "x"
            displaytable(efields)
            checkwin1(efields)
            pass
        else:
            print("field full")
            player1(efields)
    
def player2(efields):
    fulltable(efields)
    inp = int(input(" ")) - 1

    if inp > 9:
        player2(efields)

    else:

        if efields[inp] == " ":

            efields[inp] = "o"
            displaytable(efields)
            checkwin2(efields)
            pass
        else:
            print("field full")
            player2(efields)
 
def checkwin1(efields):
    indices = [i + 1 for i, x in enumerate(efields) if x == "x"]
    n = 0
    for i in range(8):
        n = i 
        if winpos[n][0] in indices and winpos[n][1] in indices and winpos[n][2] in indices:
            print("Player 1 won")
            quit()

 

def checkwin2(efields):
    indices = [i + 1 for i, x in enumerate(efields) if x == "o"]
    n = 0
    for i in range(8):
        n = i 
        if winpos[n][0] in indices and winpos[n][1] in indices and winpos[n][2] in indices:
            print("Player 2 won")
            quit()






tictactoe()
