################################################################################
#
# Computer Project 02
#
#
#
#
#
#
#
#
#
################################################################################


BANNER = """*** Welcome to the Oddly Game! ***
*Let's see if you can beat the odds!*"""

RULES = """\nOddly is a strategic two-player game that challenges your ability
to think ahead.
The game begins with two piles of stones split from an odd total number of stones.
Players take turns removing stones from the piles.
The game ends when all stones are removed. The winner? The player who ends up
with an odd number of stones!
Good luck, and don't let the computer outsmart you!"""


print(BANNER)
print(RULES)

var = int(input("\n:~Would you like to play? (0=no, 1=yes) ~:"))

hscore = 0
cscore = 0

while var == 1:
    print("\nStarting a new game...")
    stone = int(input("\n:~How many stones would you like to play? ~:"))
    while stone <=1 or stone %2 == 0:
        print("The total number of stones must be odd and greater than 1.")
        stone = int(input("\n:~How many stones would you like to play? ~:"))
    pile1 = stone//2 +1
    pile2 = stone // 2

    print("Start --> Pile 1:", pile1,", Pile 2:", pile2)

    hstones = 0
    cstones = 0

    while pile1 > 0 or pile2 > 0:

        choice = int(input("\n:~Choose a pile (1 or 2) ~:"))
        while choice not in (1, 2) or (choice == 1 and pile1 == 0) or (choice == 2 and pile2 == 0):
            print("Pile must be 1 or 2 and non-empty. Please try again.")
            choice = int(input("\n:~Choose a pile (1 or 2) ~:"))

        stonesfrompile = int(input("\n:~Choose stones to remove from pile ~:"))
        while stonesfrompile < 1 or stonesfrompile > 3 or (choice ==1 and stonesfrompile > pile1) or (choice ==2 and stonesfrompile > pile2):
            print("Invalid number of stones. Please try again.")
            stonesfrompile = int(input("\n:~Choose stones to remove from pile ~:"))

        print("\nPlayer -> Remove",stonesfrompile ,"stones from pile", choice)


        if choice == 1:
            pile1-=stonesfrompile
        else:
            pile2-=stonesfrompile

        hstones += stonesfrompile

        print("Pile 1:",pile1,", Pile 2:",pile2)

        if pile1 == 0 and pile2 ==0:
            break

        if pile1 >= pile2 and pile1 > 0:
            cchoice = 1
        else:
            cchoice = 2

        print("\nComputer -> Remove", 1,"stones from pile", cchoice)

        if cchoice == 1:
            pile1-=1
        else:
            pile2-=1

        cstones += 1
        print("Pile 1:", pile1,", Pile 2:", pile2)

        if pile1 == 0 and pile2 == 0:
            break

    print("\nStones -> human:",hstones,"; computer:",cstones)
    if hstones %2==1:
        print("CONGRATULATIONS! Player wins!")
        hscore += 1
    else:
        cscore += 1
        print("Computer wins!")

    print("\nCurrent Score -> human:",hscore,"; computer:",cscore)

    var = int(input("\n:~Would you like to play again? (0=no, 1=yes) ~:"))

print("\nThanks for playing! See you again soon!")

# Group 6
"\nComputer -> "
"Remove"
"stones from pile"
