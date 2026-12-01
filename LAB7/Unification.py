
# FOL Unification Algorithm

def is_variable(x):
    return x[0].islower()

def unify(a, b, substitution):

    if a == b:
        return substitution

    if is_variable(a):
        substitution[a] = b
        return substitution

    if is_variable(b):
        substitution[b] = a
        return substitution

    return None

# First predicate
print("Enter first predicate:")
p1 = input("Predicate name: ").strip()

n = int(input("Enter number of arguments: "))
arg1 = []

for i in range(n):
    arg1.append(input(f"Argument {i+1}: ").strip())

# Second predicate
print("\nEnter second predicate:")
p2 = input("Predicate name: ").strip()

m = int(input("Enter number of arguments: "))
arg2 = []

for i in range(m):
    arg2.append(input(f"Argument {i+1}: ").strip())

# Display expressions
print("\nFirst Expression:", p1 + "(" + ", ".join(arg1) + ")")
print("Second Expression:", p2 + "(" + ", ".join(arg2) + ")")

# Unification
print("\nUnification:")

substitution = {}

if p1 != p2 or n != m:
    print("Unification Failed!")

else:
    success = True

    for a, b in zip(arg1, arg2):
        result = unify(a, b, substitution)

        if result is None:
            success = False
            break

    if success:
        print("Unification Successful!")
        print("Substitution:", substitution)
    else:
        print("Unification Failed!")
