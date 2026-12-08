################################################################################
#
# Computer Project 04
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




# --- Banner (read-only) ---
BANNER = (
    "    TRAFFIC LIGHT FSM\n"
    "    ------------------\n"
    "        +-----------+\n"
    "        |   [RED]   |\n"
    "        | [YELLOW]  |\n"
    "        |  [GREEN]  |\n"
    "        +-----------+\n"
    "    Pedestrian Button + Timer\n"
    "    -----------------\n"
)
#------- states------

green ="GREEN"
green_wait ="GREEN_WAIT"
yellow = "YELLOW"
red = "RED"
flashyellow = "FLASH_YELLOW"
sink ="SINK"
INIT = "INIT"
validletters= "teprwTEPRW"

# All your functions definition starts here

def validlength(seq):
    #This makes sure the sequence has at least 3 characters. If it doesnt it will reprompt the user
    return len(seq) >= 3


def function(seq, state, timer):
    #is like fsmprocess but checks the entire sequence
    for ch in seq:
        state, timer = fsmprocess(state, timer, ch)
    return state, timer


def main():
    print(BANNER)
    state = INIT
    timer = 0
    while True:
        seq = input(":~Enter a sequence (t,e,p,r,w). Empty line = quit~: ")
        if seq == "":
            print("Goodbye!")
            break
        if not validlength(seq):
            print("Error: sequence must be at least 3 characters.")
            continue


        print(f"You entered: {seq}")
        state, timer = function(seq, state, timer)
        if state == sink:
            print("Invalid sequence -- ended in SINK.\n")
        else:
            print(f"Valid sequence -- final state: {state}\n")


def fsmprocess(state, timer, ch):
    #the looks at one character in the sequence and returns a new value for state and timer

    ch = ch.lower()


    if state == sink:
        return sink, timer

    if ch not in validletters:
        return sink, timer

    if state== INIT:
        if ch == "t":
            return green, timer
        elif ch == "e":
            return red, timer
        elif ch == "p":
            return flashyellow, timer
        elif ch == "w":
            return INIT, timer

    elif state == green:
        if ch == "t":
            return yellow, timer
        elif ch == "w":
            return green_wait, timer
        elif ch == "e":
            return red, timer
        elif ch == "p":
            return flashyellow, timer
    elif state == green_wait:
        if ch == "t":
            return yellow, timer
        elif ch == "w":
            return green_wait, timer
        elif ch == "e":
            return red, timer
        elif ch == "p":
            return flashyellow, timer
    elif state == yellow:
        if ch == "t" or ch == "e":
            return red, timer
        elif ch == "p":
            return flashyellow, timer
        elif ch == "w":
            return yellow, timer
    elif state == flashyellow:
        if ch == "t" or ch == "p" or ch == "w":
            return flashyellow, timer
        elif ch == "r" or ch == "e":
            return red, timer
    elif state == red:
        if ch == "t":
            return green, timer
        elif ch == "e":
            return red, timer
        elif ch == "p":
            return flashyellow, timer
        elif ch == "w":
            return red, timer

    return state, timer


if __name__ == "__main__":
    main()

