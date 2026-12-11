# The Museum of Things That Never Happened

## Project Description
This is a text-based adventure game written in Python.
The player explores a mysterious museum, interacts with
characters, collects items, and makes choices that lead
to different endings.

## Game Objectives
- Explore the three museum exhibits.
- Interact with NPCs to discover hidden secrets.
- Collect inventory items to unlock different endings.
- Make choices that affect the player's journey.
- Discover the truth about the museum and choose
  your final fate.

## Core Game Features
- Three story paths
- Three different endings
- Five locations or major events
- Five NPC interactions
- Five inventory items
- Two interactive gameplay challenges
- Story branching using dictionaries and lists
- Input validation
- Inventory management system
- Timestamped audit logging
- Save and load game progress
- SHA-256 tamper detection
- Error handling for missing or modified save files

## Story Paths
1. Room of Unsent Letters: The player discovers a
   sealed letter and meets the Ghost Writer.
2. Hall of Missing Cities: The player meets the
   Map Keeper and discovers a hidden location.
3. Basement of Broken Clocks: The player meets the
   Clockmaker and learns about the broken clock.

## Story Endings
1. Escape the Museum: The player uses the Silver Key
   to escape.
2. Become the New Curator: The player collects the
   Sealed Letter and Missing City Map.
3. Destroy the Museum: The player collects the
   Broken Clock Hand and Memory Photograph.

## Locations and Major Events
1. Museum opening scene
2. Room of Unsent Letters
3. Hall of Missing Cities
4. Basement of Broken Clocks
5. Final Exhibition

## NPC Interactions
- Curator: Appears in the opening scene and introduces
  the museum.
- Ghost Writer: Appears in the Room of Unsent Letters
  and provides the Silver Key.
- Map Keeper: Appears in the Hall of Missing Cities
  and provides the Missing City Map.
- Clockmaker: Appears in the Basement of Broken Clocks
  and provides the Broken Clock Hand.
- Forgotten Visitor: Appears after visiting the three
  rooms and provides the Memory Photograph.

## Inventory Items
- Sealed Letter: Required for the New Curator ending.
- Silver Key: Required for the Escape ending.
- Missing City Map: Required for the New Curator ending.
- Broken Clock Hand: Required for the Destroy ending.
- Memory Photograph: Required for the Destroy ending.
Players can view their inventory from the main hall,
NPC interactions, the Room of Unsent Letters, and
the ending selection menu.

## Team Members
Group Number: 1
### Core Engine + Integration
- Likitha Sri Hurre
- Ibrahim Raza

Responsibilities:
- Main game engine and game loop.
- Game state management.
- Menu navigation and scene transitions.
- Integration of game modules.

### Story + Gameplay Systems
- Sara Alhende
- Ariana Qasimzada

Responsibilities:
- Story development and branching.
- NPC interactions and dialogue.
- Inventory management.
- Development of the three story paths and endings.
- Game testing and project documentation.

### Challenges + Cybersecurity
- Aden Wicent Lai
- Amanuel Aberra

Responsibilities:
- Gameplay challenges and puzzles.
- Input validation and error handling.
- Audit logging.
- Save and load system.
- Save file tamper detection.


### Team Communication

The team uses GroupMe to communicate, coordinate responsibilities, share project updates, and discuss development progress.

## How to Run the Game
1. Open the project folder in VS Code.
2. Open the terminal.
3. Run the following command:

```bash
python3 main.py
```
4. Follow the instructions displayed in the terminal.
5. Enter the numbers to explore rooms, interact with
   characters, collect items, and choose an ending.

## Gameplay Challenges

### Challenge 1: Missing Cities Puzzle
- Location: Hall of Missing Cities.
- The Map Keeper asks the player to solve a riddle.
- Success: The player receives the Missing City Map.
- Failure: The player can try again without leaving the puzzle.
- Invalid inputs are rejected, and attempts are counted.

### Challenge 2: Broken Clocks Puzzle
- Location: Basement of Broken Clocks.
- The Clockmaker asks the player to identify the next time in a sequence.
- Success: The player receives the Broken Clock Hand.
- Failure: After three incorrect answers, a time disturbance occurs and the challenge resets.
- Invalid time formats are rejected.

Both challenges allow players to view their inventory
by typing inventory or leave the challenge by typing exit.
Challenge results and invalid inputs are recorded in the audit log.

## Development Challenges

- Connecting the three story paths and NPC interactions.
- Managing inventory items and their requirements.
- Creating three different endings based on player choices.
- Handling invalid user input.
- Integrating Python files and resolving GitHub merge conflicts.
- Implementing and testing the save and load system.
- Testing all three endings and security features.

## Cyber Pack

### Input Validation
Invalid menu choices are handled safely, and players are prompted to enter a valid choice.

### Audit Logging
The game records important events in audit_log.txt with timestamps, event names, and results.

Recorded events include:
- Game start and end.
- Invalid user input.
- Challenge success and failure.
- Save and load success and failure.
- Detection of modified save files.

### Save and Load System
Players can save and load their inventory and story progress using options 5 and 6 in the room selection menu.

### Tamper Detection
The game uses SHA-256 hashing to check the integrity of saved game data. The save data is stored in save_game.txt, and its hash is stored in save_hash.txt.

If the saved data is modified without updating the original hash, the game displays a warning and rejects the modified save file.

## Testing

Sara and Ariana collaborated on developing and testing the game, including story paths, endings, NPC interactions, inventory management, gameplay challenges, and security features.

## Project Flowchart
![Project Flowchart](docs/flowchart.png)

## Outside Learning Resources

The following resources provide explanations of Python concepts
included in the project.

### Python Main Function
- https://www.youtube.com/watch?v=sugvnHA7ElY
- Explains how `if __name__ == "__main__"` controls when
  the game starts.

### Python Enumerate
- https://realpython.com/python-enumerate/
- Explains how `enumerate()` provides numbered menu choices.

### JSON
- https://www.youtube.com/watch?v=9N6a-VLBa2I
- https://docs.python.org/3/library/json.html
- Explains how Python data can be converted into JSON
  for saving and loading game progress.

### SHA-256 Hashing
- https://docs.python.org/3/library/hashlib.html
- Explains hashing and how it can be used to detect
  changes to saved game data.

  ### Date and Time
- https://docs.python.org/3/library/datetime.html
- Explains how timestamps are generated and formatted
  for the audit logging system.

### Python Lists and Dictionaries
- https://docs.python.org/3/tutorial/datastructures.html
- Explains list and dictionary methods, including
  clear(), extend(), and update(), which are used
  when restoring saved game progress.
  
  ## Course Materials

The following course materials provide examples of Python
concepts and techniques relevant to our project:

- Final Project Slides
- Group Project: Text-Based Adventure Game Instructions
- inventory.py
- StoryAndCombat.py
- menuPLUSvalidation.py
- loading_saving_gameFile.py
- combat.py

These materials cover inventory management, story branching,
dictionaries, lists, functions, input validation, gameplay
challenges, and file handling.

## Code and Concept Explanations

### Story and Gameplay
- File: content/story.py
- Dictionaries and lists organize the story scenes,
  player choices, and story progress.
- enumerate() automatically numbers menu choices.
- main.py is the entry point that starts the game.
- engine/game_engine.py manages game execution and handles interruptions.

### NPC Interactions
- File: content/npcs.py
- Functions, loops, and conditional statements manage
  character dialogue and player decisions.

### Inventory Management
- File: systems/inventory.py
- Lists and dictionaries store inventory items
  and their descriptions.

### Gameplay Challenges
- File: systems/challenges.py
- Conditional statements and input validation
  determine whether players solve the puzzles.

### Audit Logging
- File: security/security.py
- The datetime module generates timestamps.
- File handling records game events and their results.

### Save and Load System
- File: security/save_load.py
- JSON stores and restores game progress.
- SHA-256 hashing checks saved data for modifications.
- Exception handling manages file-related errors.
## Source Acknowledgments

The following references explain programming techniques
included in the project:

- Story and menu numbering (content/story.py):
  Python enumerate tutorial and course examples.

- Game execution (main.py and engine/game_engine.py):
  Python main function tutorial.
- Inventory management (systems/inventory.py):
  Course inventory examples and Python data structures
  documentation.

- Gameplay challenges (systems/challenges.py):
  Course gameplay and input validation examples.

- Audit logging (security/security.py):
  Python datetime documentation and file handling examples.

- Save and load system (security/save_load.py):
  Python JSON documentation and JSON tutorial.

- Tamper detection (security/save_load.py):
  Python hashlib documentation and the SHA-256 approach
  recommended in the project instructions.
  