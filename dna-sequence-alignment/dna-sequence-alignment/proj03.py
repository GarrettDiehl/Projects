BANNER = (
    "============================================\n"
    "    PROJECT HELIX: DNA ALIGNMENT\n"
    "============================================\n"
    "    Optimizing DNA Storage & Transmission\n"
    "    Accelerating Bioinformatics Research\n"
    "\n"
    "    A--T   C--G   G--C   T--A   A--T   G--C\n"
    "    |      |      |      |      |      |\n"
    "    T--A   G--C   C--G   A--T   T--A   C--G\n"
    "============================================"
)

MENU = (
    "\nPlease choose one of the options below:\n"
    "  A. DNA Sequence Alignment\n"
    "  H. Display the menu of options.\n"
    "  X. Exit."
)

ACTION = (
    "\n:~What do you want to do:\n"
    "  a (add indel)\n"
    "  d (delete indel)\n"
    "  s (score)\n"
    "  q (quit) ~:"
)

DNA_LETTERS = "ATCGatcg"

print(BANNER)
print(MENU)

menuinput = input("\n:~Enter option ~:").upper()

while menuinput != "X":

    if menuinput == "A":
        valid = False
        while not valid:
            StrandA = input("\n:~Input String 1 ~:")
            if StrandA == "":
                print("Invalid characters in the DNA sequence")
                continue
            valid = True
            for ch in StrandA:
                if ch not in DNA_LETTERS:
                    print("Invalid characters in the DNA sequence")
                    valid = False
                    break
        valid = False
        while not valid:
            StrandB = input(":~Input String 2 ~:")
            if StrandB == "":
                print("Invalid characters in the DNA sequence")
                continue
            valid = True
            for ch in StrandB:
                if ch not in DNA_LETTERS:
                    print("Invalid characters in the DNA sequence")
                    valid = False
                    break
        actioninput = input(ACTION).upper()

        while actioninput != "Q":
            if actioninput == "A":
                choice = input("\n:~Work on which string (1 or 2) ~:")
                if choice == "1":
                    dna = StrandA
                elif choice == "2":
                    dna = StrandB
                else:
                    print("Invalid option. Please try again")
                    actioninput = input(ACTION).upper()
                    continue

                index = int(input(":~Before what index ~:"))
                if index < 0 or index > len(dna):
                    print("Insert index out of range")
                    actioninput = input(ACTION).upper()
                    continue

                dna = dna[:index] + "-" + dna[index:]
                if choice == "1":
                    StrandA = dna
                else:
                    StrandB = dna

            elif actioninput == "D":
                choice = input("\n:~Work on which string (1 or 2) ~:")
                if choice == "1":
                    dna = StrandA
                elif choice == "2":
                    dna = StrandB
                else:
                    print("Invalid option. Please try again")
                    actioninput = input(ACTION).upper()
                    continue
                index = int(input(":~Delete what ~:"))
                if index < 0 or index >= len(dna):
                    print("Delete index out of range")
                    actioninput = input(ACTION).upper()
                    continue
                if dna[index] != "-":
                    print("Not an indel")
                    actioninput = input(ACTION).upper()
                    continue

                dna = dna[:index] + dna[index + 1:]
                if choice == "1":
                    StrandA = dna
                else:
                    StrandB = dna

            elif actioninput == "S":
                matches = 0
                mismatches = 0
                stringcounta = ""
                stringcountb = ("")

                maxlength = max(len(StrandA), len(StrandB))
                for i in range(maxlength):
                    cnumber1 = StrandA[i] if i < len(StrandA) else "-"
                    cnumber2 = StrandB[i] if i < len(StrandB) else "-"
                    if cnumber1 == "-" or cnumber2 == "-":
                        mismatches += 1
                        stringcounta += cnumber1
                        stringcountb += cnumber2
                    elif cnumber1.upper() == cnumber2.upper():
                        matches += 1
                        stringcounta += cnumber1.lower()
                        stringcountb += cnumber2.lower()
                    else:
                        mismatches += 1
                        stringcounta += cnumber1.upper()
                        stringcountb += cnumber2.upper()
                print(f"\nMatches: {matches} Mismatches: {mismatches}")
                print(f"String 1: {stringcounta}")
                print(f"String 2: {stringcountb}")

            else:
                print("Invalid option. Please try again")

            actioninput = input(ACTION).upper()

        menuinput = input("\n:~Enter option ~:").upper()

    elif menuinput == "H":
        print(MENU)
        menuinput = input("\n:~Enter option ~:").upper()

    else:
        print("Invalid option. Please try again")
        menuinput = input("\n:~Enter option ~:").upper()

print("Exiting program...\nBeware of computational biologist they screw genes and protein!")
