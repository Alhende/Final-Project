# Player progress for The Museum of Things That Never Happened

from security.save_load import load_game, save_game
from systems.inventory import inventory, item_descriptions


SCENES = ["museum_hall", "letters", "cities", "clocks", "final_exhibition"]
DEFAULT_FLAGS = {
    "met_forgotten_visitor": False,
    "visited_letters": False,
    "visited_cities": False,
    "visited_clocks": False,
    "has_clue": False,
    "found_letter": False,
    "found_map": False,
    "found_clock_hand": False,
}

current_scene = "museum_hall"
story_flags = DEFAULT_FLAGS.copy()


# Keep track of which scene the player is in
def enter_scene(scene):
    global current_scene
    current_scene = scene


# Tell the game engine which scene the player is in
def get_scene():
    return current_scene


# Save the player's progress
def save_progress():
    save_game(inventory, story_flags, current_scene=current_scene)


# Check the save before changing the player's progress
def valid_progress(data):
    items = data.get("inventory")
    flags = data.get("story_flags")
    scene = data.get("current_scene", "museum_hall")
    if not isinstance(items, list) or not isinstance(flags, dict):
        return False

    for item in items:
        if not isinstance(item, str) or item not in item_descriptions:
            return False

    # Only accept the story flag names the game actually uses
    for name, decision in flags.items():
        if name not in DEFAULT_FLAGS or not isinstance(decision, bool):
            return False

    return scene in SCENES


# Restore the player's progress
def load_progress():
    data = load_game(validate=valid_progress)
    if data is None:
        return False

    # Rebuild the inventory without adding the same item twice
    inventory.clear()
    for item in data["inventory"]:
        if item not in inventory:
            inventory.append(item)
    story_flags.clear()
    story_flags.update(DEFAULT_FLAGS)
    story_flags.update(data["story_flags"])
    enter_scene(data.get("current_scene", "museum_hall"))
    return True
