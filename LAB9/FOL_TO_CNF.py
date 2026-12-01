
import re

def fol_to_cnf(expression):
    expression = expression.replace(" ", "")
    expression = expression.replace("->", "|")

    expression = expression.replace("∀", "FORALL ")
    expression = expression.replace("∃", "EXISTS ")
    expression = expression.replace("∧", "&")
    expression = expression.replace("∨", "|")
    expression = expression.replace("¬", "~")

    expression = re.sub(r'FORALL\s*([a-zA-Z])', r'FORALL(\1)', expression)
    expression = re.sub(r'EXISTS\s*([a-zA-Z])', r'EXISTS(\1)', expression)

    print("\nFOL to CNF Conversion:")
    print("Original Expression:", expression)

    expression = re.sub(r'FORALL\([a-zA-Z]\)', '', expression)
    expression = re.sub(r'EXISTS\([a-zA-Z]\)', '', expression)

    expression = expression.replace("~~", "")
    expression = expression.replace("~(", "(")

    print("CNF:", expression)


expr = input("Enter expression: ")
fol_to_cnf(expr)
