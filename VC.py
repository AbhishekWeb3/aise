import random

num_rooms = int(input("Enter the number of rooms: "))

visited = set()
current_room = random.randint(1, num_rooms)

while len(visited) < num_rooms:

    print(f"\nVacuum Agent is in Room {current_room}")

    status = input("Enter room status (Clean/Dirty): ").strip().capitalize()

    if status == "Dirty":
        print("Action: Cleaning the room...")
    elif status == "Clean":
        print("Action: Room is already clean.")
    else:
        print("Invalid room status!")
        continue

    visited.add(current_room)

    if len(visited) == num_rooms:
        break

    current_room += 1
    if current_room > num_rooms:
        current_room = 1

print("\nAll rooms have been inspected.")
print("Vacuum Agent has completed its task.")