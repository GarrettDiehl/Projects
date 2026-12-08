# demo using treasure_hunt.py
from treasure_hunt import Map, Player, Item

# 1) Create an Item (treasure, Trap)
treasure = Item("Treasure")
print(f"Treasure: {treasure}")
trap= Item("Trap")
print(f"Trap: {trap}")

# 2) Create a 5x5 map and display it
game_map = Map(size=5)
print("Initial empty map:")
print(game_map.display())

# 3) Place 2 Treasures at known and random spots
used_pos = set()
position = (1, 2) # known spot
game_map.place_item(Item("Treasure"), position)
used_pos.add(position)
position = game_map.generate_random_position() # random spot
game_map.place_item(Item("Treasure"), position)
used_pos.add(position)

# 4) Place 1 Trap at known spot
position = (2,2)
game_map.place_item(Item("Trap"),   position)
used_pos.add(position)

# 5) Create and Add a player at (0, 0)
player_name = f"Player#{1}"
p = Player(name=player_name, position=(0, 0))
game_map.add_player(p)
print("\nInitial map:")
print("    " + game_map.display())
print("Initial status:")
print(p.check_status())

# 6) Add a player at (3, 3) and then remove it
player_name = f"Player#{2}"
p = Player(name=player_name, position=(3, 3))
game_map.add_player(p)
print("\nInitial map:")
print("    " + game_map.display())
game_map.remove_player(player_name)
print("\nUpdated map:")
print("    " + game_map.display())

# --- Move the player one step, collect any item, then show the map & status.--------
# Move to the Treasure at (1, 2), then to the Trap at (2, 2)
# (1, 0), (1, 1), (1, 2) -> collects Treasure (+25), (2, 2) -> hits Trap (-5)
directions = ["down", "right", "right", "down"]

player_name = f"Player#{1}"
p = game_map.players[player_name]
for direction in directions:
    new_pos = p.move(direction)
    if game_map.is_valid_move(new_pos):
        p.position = new_pos
        # If there's an item here, pick it up
        item = game_map.remove_item(new_pos)
        p.collect_item(item)
    print(f"\nAfter moving {direction!r}:")
    print("Map:")
    print("    " + game_map.display())
    print("Status:")
    print(p.check_status())


# Final summary
print("\nFinal:")
print(p.check_status())



