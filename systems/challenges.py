# Challenge 1: Missing Cities Puzzle
from security.security import audit_log
from systems.inventory import add_item, show_inventory
def missing_cities_puzzle():
    print("\nMISSING CITIES PUZZLE") 
    print("Map Keeper: Solve this riddle to receive the map.")
    print("What has cities, roads, and rivers, but no people?")
    
    attempts = 0
    while True:
        answer = input("Enter your answer(or type 'exit' to leave and 'inventory' to look through inventory): ").strip().lower()
        if answer == 'exit':
            print("you've left the puzzle")
            audit_log("Missing cities puzzle", "Exited")
            return False
        if answer == "inventory":
            show_inventory()
            continue
        
        try:
            if not answer or answer.isdigit() or not all(char.isalpha() or char.isspace() for char in answer):
                raise ValueError
        except ValueError:
            print("This cannot be transcribed, try again ; use only letters")
            audit_log("Missing Cities Puzzle", "Invalid Input")
            continue 
        attempts += 1
            
        if answer == "map" or answer == "a map":
            print("Correct! You unlocked the Missing City Map.", "Success")
            audit_log("Missing Cities Puzzle", "Success")
            return True
        print("Incorrect. try again.", f"Attempts: {attempts}")
        audit_log("Missing Cities Puzzle", "Failure")

# Challenge 2: Broken Clocks Puzzle
def broken_clocks_puzzle():
    print("\nBROKEN CLOCKS PUZZLE")
    print("Clockmaker: I've been trying to understand these clocks for years.")
    print("Maybe you can figure out what I missed.")
    print("Look at the times and tell me what comes next.")
    print("But be careful if you input the incorrect time a time disturbance happens")

    clock1 = "4:32"
    clock2 = "7:47"
    clock3 = "11:02"

    failures = 0

    print("\nClock 1:", clock1)
    print("Clock 2:", clock2)
    print("Clock 3:", clock3)

    # Asks the player to put an answer
    while True:
        answer = input("\nWhat time comes next? (Type 'exit' to leave the challenge or 'inventory' to look through inventory) ").strip().lower()
 
        if answer == "exit":
            print("You left the challenge, Clockmaker is still waiting for your help")
            audit_log("Broken Clocks Puzzle", "Exit")
            return False
            
        if answer == "inventory":
            show_inventory()
            continue
       

        if answer == "":
            print("The Clockmaker cannot see anything. Try again.")
            audit_log("Broken Clocks Puzzle", "Invalid Input")
            continue

        # Make sure the player enters numbers instead of letters & records
        if not answer.replace(":", "").isdigit():
            print(f"{answer} isn't a valid time. Try using numbers.")
            audit_log("Broken Clocks Puzzle", "Invalid Input")
            continue
        #checks answer if it is a real time
        if ":" in answer:
            clock_parts = answer.split(":")

            if len(clock_parts) != 2:
                print("Clockmaker doesn't recognize that format please make it (hour:minute).")
                audit_log("Broken Clocks Puzzle", "Invalid Input")
                continue

            hour, minute = clock_parts

            if hour == "" or minute == "":
                print("You must enter both hour and minute.")
                audit_log("Broken Clocks Puzzle", "Invalid Input")
                continue
                
            if int(hour) > 12 or int(hour) < 1 or int(minute) > 59:
                print("Clockmaker has never seen this time before. Try again.")
                audit_log("Broken Clocks Puzzle", "Invalid Input")
                continue

        # Checks if the answer is correct
        if answer == "2:17" or answer == "217":
            print("\nThe last clock starts moving...")
            print("Then all three clocks stop at once.")
            print("Clockmaker: I can't believe you actually solved it!")
            #Gives Broken clock hand when challenge beaten
            print("You received the Broken Clock Hand!")

            audit_log("Broken Clocks Puzzle", "Success")
            return True
            #Created a failure counter, once the player reaches 3 tries it resets.
        else:
            failures += 1

            print(f"{answer} isn't correct. The ground rumbles.")
            

            audit_log("Broken Clocks Puzzle", "Failure")

            if failures == 3:
                print("\nThe clocks start spinning backwards!")
                print("Clockmaker: No! A Time Disturance!")
                print("The challenge starts over.")

                failures = 0

            continue
