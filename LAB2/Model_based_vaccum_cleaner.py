
rooms = {'A': 'Dirty', 'B': 'Dirty'}

memory = []

current = input("Enter initial room (A/B): ").upper()

visited = 0
count = len(rooms)

while visited < count:
    print("\nLocation:", current)
    print("Room A:", rooms['A'])
    print("Room B:", rooms['B'])

    if rooms[current] == 'Dirty':
        print("Suck")
        rooms[current] = 'Clean'
        memory.append(current + " cleaned")

    else:
        print("Already Clean")

    visited += 1

    if current == 'A':
        current = 'B'
        print("Move to B")
    else:
        current = 'A'
        print("Move to A")

print("\nFinal Room Status:", rooms)
print("Memory:", memory)
