# Fonctionnalité générée par IA
def calculator(a, b, operation):
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        if b == 0:
            return "Erreur: division par zéro"
        return a / b
    else:
        return "Opération inconnue"

print(calculator(10, 5, "add"))
print(calculator(10, 5, "divide"))