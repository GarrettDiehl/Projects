###########################################################
# Computer Project 07
#
# Description:
# This program simulates a Treasure Hunt game where multiple
# players move on a grid-based map to collect treasures and
# avoid traps. Players take turns moving in four directions.
# Treasures increase score, traps decrease score.
#
# The game ends when:
# - All players quit
# - A player reaches 100 points
# - All treasures are collected
#
# The program uses classes Player, Map, and Item provided
# in the treasure_hunt module.
###########################################################


# Allowed import statements
from treasure_hunt import Player, Map, Item





#------banner and rules (read-only)-----------------
banner = ("WELCOME TO THE TREASURE HUNT!\n"
"Ahoy, brave adventurers!\n"
"Prepare yourself for an epic journey across \nMAP OF LEGENDS where treasures glitter and \ntraps await the unwary!"
)

rules = (
"\nIn this game:\n- T represents Treasure (25 points)\n- X represents Trap (-5 points)\n- P represents Player"
"\n- . represents Empty space\nCollect treasures and avoid traps to win!\n"
)


# write your functions here
def getvalidnumber(prompt, low, high):
    """Get a valid integer input within a specified range. The function repeatedly asks the user for input until a valid integer is entered that falls between the given low and high bounds"""
    while True:
        try:
            num = int(input(prompt))
            if num < low or num > high:
                print("Please enter a number between {} and {}".format(low, high))
            else:
                return num
        except:
            print("Please enter a valid number")

def placeitems(gamemap, size):
    """The function places a number of treasures equal to the map size and a number of traps equal to (size - 2). Each item is placed at a unique random position on the map"""
    used = set()
    for i in range(size):
        while True:
            position = gamemap.generate_random_position()
            if position not in used:
                used.add(position)
                gamemap.place_item(Item("Treasure"), position)
                break
    for i in range(size -2):
        while True:
            position = gamemap.generate_random_position()
            if position not in used:
                used.add(position)
                gamemap.place_item(Item("Trap"),position)
                break
    return used

def setup_map(size):
    """Create and return a game map of given size. This function initializes a Map object with the given size, representing a square grid where the game will take place."""
    return Map(size)

def placeplayers(gamemap, num_players,used):
    """Create and return a game map of given size. Each player is assigned a unique name and is placed at a random position that does not overlap with existing items or other players."""
    for i in range(num_players):
        name = "Player#{}".format(i+1)
        while True:
            position = gamemap.generate_random_position()
            if position not in used:
                used.add(position)
                player = Player(name, position)
                gamemap.add_player(player)
                break

def displayplayers(gamemap):
    """Display all players' status. This includes each player's name, position, inventory, and score."""
    print("\nPlayers:")
    for player in gamemap.players.values():
        print(player.check_status())

def gamestate(gamemap):
    """Display players, map, and remaining treasures. This includes all player information, the visual map layout, and the number of treasures remaining on the map."""
    displayplayers(gamemap)
    print("\nGame Map:{}\n".format(gamemap.display()))
    treasures = treasures_remaining(gamemap)
    print("Treasures remaining: {}".format(treasures))

def playermove(gamemap,player, direction):
    """The function checks whether the move is valid and whether the destination is occupied by another player. If valid, the player's position is updated."""
    old_position = player.position
    new_position = player.move(direction)

    if not gamemap.is_valid_move(new_position):
        print("Invalid move! {} stays at {}".format(player.name, old_position))
        return False
    positions = gamemap.get_player_positions()
    if new_position in positions:
        for position,name in positions.items():
            if new_position == position:
                print("Position occupied by {}! {} stays at {}".format(name, player.name, old_position))
                return False
    player.position = new_position
    return True

def handle_item(player, gamemap):
    """If the player lands on a treasure or trap, the item is removed from the map, added to the player's inventory, and the player's score is updated"""
    item = gamemap.get_item(player.position)

    if item:
        gamemap.remove_item(player.position)
        player.collect_item(item)
        if item.name == "Treasure":
            print("{} found Treasure! Score: {}".format(player.name, player.score))
        else:
            print("{} fell into the Trap! Score: {}".format(player.name, player.score))

def check_winner(gamemap):
    """Handle item collection at player's position.  A player wins if they reach a score of at least 100 or if all treasures are collected."""
    players = list(gamemap.players.values())
    for p in players:
        if p.score >= 100:
            return p
    treasures = any(item.name == "Treasure" for item in gamemap.items)
    if not treasures:
        players.sort(key=lambda p:(-p.score,sum(1 for i in p.inventory if i.name=="Trap"),p.name))
        return players[0]
    return None

def get_direction(name, position):
    """Get a valid direction input from the user. The function repeatedly asks for input until a valid direction or 'quit' is entered."""
    while True:
        d = input(":~Enter direction (up/down/left/right) or 'quit' to leave ~:")
        if d in ["up", "down", "left", "right", "quit"]:
            return d
        else:
            print("--------------------------------------------------")
            print("\nInvalid direction! Please try again.\n")
            print("--------------------------------------------------")
            print("{}'s turn. Current position: {}".format(name, position))
def treasures_remaining(gamemap):
    """Return number of treasures left on the map. This function scans the map's item list and counts how many
    treasures are still present and not yet collected."""
    return sum(1 for item in gamemap.items if item.name == "Treasure")

def main():
    print(banner)
    print(rules)

    num_players = getvalidnumber(":~Enter the number of players (2-4) ~:", 2, 4)
    size = getvalidnumber("\n:~Enter the map size (5-8) ~:", 5, 8)

    print("\n==================================================")
    print("Starting game with {} players on a {}x{} map".format(num_players, size, size))
    print("==================================================\n")

    gamemap = setup_map(size)
    used = placeitems(gamemap, size)
    placeplayers(gamemap, num_players, used)
    current = 0

    while True:
        if not gamemap.players:
            print("\n==================================================")
            print("Game Over! All players have quit!")
            print("==================================================")
            break

        gamestate(gamemap)
        player_names = list(gamemap.players.keys())
        if current >= len(player_names):
            current = 0
        name = player_names[current]
        if name not in gamemap.players:
            if len(gamemap.players) > 0:
                current = (current + 1) % len(gamemap.players)
            continue

        player = gamemap.players[name]
        print("\n--------------------------------------------------")
        print("{}'s turn. Current position: {}".format(name, player.position))

        direction = get_direction(name, player.position)
        print("--------------------------------------------------\n")

        if direction == "quit":
            print("{} has left the game!".format(name))
            gamemap.remove_player(name)
        else:
            moved = playermove(gamemap,player, direction)
            if moved:
                item = gamemap.get_item(player.position)

                if item:
                    handle_item(player, gamemap)
                else:
                    print("{} moved to {}".format(player.name, player.position))

        winner = check_winner(gamemap)
        if winner:
            print("\n==================================================")
            print("Game Over! {} wins with score {}!".format(winner.name, winner.score))
            print("==================================================")
            break
        if len(gamemap.players) > 0:
            current = (current + 1) % len(gamemap.players)

    print("\nThanks for playing Treasure Hunt! Goodbye!")




if __name__ == "__main__":
    main()