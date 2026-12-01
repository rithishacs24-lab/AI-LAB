
Room = {'A': 'Dirty', 'B': 'Dirty'}
Vaccum = 'A'
Steps = 2

for i in range(Steps):
    print(f"Vaccum is in Room {Vaccum}")
    print(f"Room {Vaccum} is {Room[Vaccum]}")

    if Room[Vaccum] == 'Dirty':
        print("Action: Suck")
        Room[Vaccum] = 'Clean'
    else:
        print("Action: Move")

        if Vaccum == 'A':
            Vaccum = 'B'
        else:
            Vaccum = 'A'

print("Final Room Status:", Room)
