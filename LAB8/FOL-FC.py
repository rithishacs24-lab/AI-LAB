
def parse_fact(fact):
    name = fact[:fact.index("(")].strip().lower()
    args = fact[fact.index("(") + 1:fact.rindex(")")].split(",")
    return name, tuple(x.strip().lower() for x in args)


def forward_chaining(facts, query):
    changed = True

    while changed:
        changed = False

        for name, args in list(facts):

            if name == "missile":
                new_fact = ("weapon", args)

                if new_fact not in facts:
                    facts.add(new_fact)
                    print("New fact derived: Weapon(" + args[0] + ")")
                    changed = True

            if name == "enemy" and len(args) == 2 and args[1] == "america":
                new_fact = ("hostile", (args[0],))

                if new_fact not in facts:
                    facts.add(new_fact)
                    print("New fact derived: Hostile(" + args[0] + ")")
                    changed = True

        for name, args in list(facts):

            if name == "american":
                person = args[0]

                for n, a in list(facts):

                    if n == "sells" and len(a) == 3 and a[0] == person:
                        item = a[1]
                        country = a[2]

                        if ("weapon", (item,)) in facts and ("hostile", (country,)) in facts:
                            new_fact = ("criminal", (person,))

                            if new_fact not in facts:
                                facts.add(new_fact)
                                print("New fact derived: Criminal(" + person + ")")
                                changed = True

    return parse_fact(query) in facts


facts = set()

n = int(input("Enter no. of facts: "))

for i in range(n):
    fact = input("Enter fact: ")
    facts.add(parse_fact(fact))

query = input("Enter query: ")

result = forward_chaining(facts, query)

print("\nFinal Knowledge Base:")

for name, args in sorted(facts):
    print(name.capitalize() + "(" + ",".join(args) + ")")

print("\nQuery is", "TRUE" if result else "FALSE")

if result:
    name, args = parse_fact(query)
    print(args[0].capitalize(), "is Criminal")
else:
    print("Query cannot be proved")
