
from itertools import product

# Input propositions
n = int(input("Enter number of propositions: "))

symbols = []
for i in range(n):
    p = input("Enter proposition name: ").strip()
    symbols.append(p)

# Input knowledge base statements
m = int(input("Enter number of KB statements: "))

kb = []
for i in range(m):
    statement = input("Enter KB statement: ").strip()
    kb.append(statement)

# Input query
query = input("Enter the query: ").strip()

# Function to evaluate logical expressions
def evaluate(expression, values):
    expression = expression.replace("->", "<=")
    
    for symbol in symbols:
        expression = expression.replace(
            symbol, str(values[symbol])
        )

    expression = expression.replace("<=", "IMPLIES")

    # Handle implication
    if "IMPLIES" in expression:
        left, right = expression.split("IMPLIES")
        return (not eval(left.strip())) or eval(right.strip())

    return eval(expression)

# Check all possible combinations
print("\nKnowledge Base:")
for statement in kb:
    print(statement)

print("\nChecking all possible combinations:")

print("\nTruth Table:")
print(" | ".join(symbols), "| KB | Query")
print("-" * 35)

entailment = True
valid_models = []

for combination in product([False, True], repeat=n):

    values = dict(zip(symbols, combination))

    kb_result = all(
        evaluate(statement, values) for statement in kb
    )

    query_result = evaluate(query, values)

    print(
        " | ".join(str(values[s]) for s in symbols),
        "|", kb_result, "|", query_result
    )

    if kb_result:
        valid_models.append(values)

        if not query_result:
            entailment = False

# Final result
print("\nResult:")

if entailment and valid_models:
    print("Knowledge base entails the query.")
else:
    print("Knowledge base does not entail the query.")
