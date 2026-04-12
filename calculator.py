# Bug fix: ajout de la validation des types
def safe_calculator(a, b, operation):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        return "Erreur: les arguments doivent être des nombres"
    return calculator(a, b, operation)

print(safe_calculator(10, "abc", "add"))
print(safe_calculator(10, 5, "multiply"))