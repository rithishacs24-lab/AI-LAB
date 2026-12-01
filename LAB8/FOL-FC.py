


facts = []

n = int(input("Enter no. of facts: "))

for i in range(n):
    fact = input("Enter fact: ").strip()
    facts.append(fact)

query = input("Enter query: ").strip()

print("\n")


new_facts = []

while True:
    added = False

    for fact in facts:

       
        if fact.startswith("Missile("):
            x = fact[8:-1]
            result = "Weapon(" + x + ")"

            if result not in facts:
                facts.append(result)
                new_facts.append(result)
                print("New fact derived:", result)
                added = True

    
    for a in facts:
        if a.startswith("American("):
            x = a[9:-1]

            for e in facts:
                if e.startswith("Enemy("):
                    y = e[6:-1].split(",")

                    if len(y) == 2 and y[1].strip() == "America":

                        for w in facts:
                            if w.startswith("Weapon("):
                                z = w[7:-1]

                                sell = "Sells(" + x + "," + z + "," + y[0].strip() + ")"

                                if sell in facts:
                                    result = "Criminal(" + x + ")"

                                    if result not in facts:
                                        facts.append(result)
                                        new_facts.append(result)
                                        print("New fact derived:", result)
                                        added = True

    if not added:
        break


print("\nFinal Knowledge Base:")

for fact in facts:
    print(fact)


print("\nQuery is", "TRUE" if query in facts else "FALSE")

if query in facts:
    print(query[9:-1], "is criminal.")
