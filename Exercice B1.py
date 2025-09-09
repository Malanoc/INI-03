# ==============================================================
#  Auteur        : Marc Schilter
#  Date création : 02.09.2025
#  Dernière modif: 02.09.2025
#  Présentation  : Ce programme implémente une calculatrice simple.
#                  Il demande deux nombres entiers positifs à
#                  l’utilisateur, vérifie la validité de la saisie,
#                  puis demande une opération (+, -, * ou /).
#                  Le programme effectue le calcul correspondant,
#                  gère l’erreur de division par zéro et affiche le résultat.
#  Encodage      : UTF-8
#  Version       : 1.0
# ==============================================================
# Demande à l'utilisateur deux nombres
nombre1 = input("Entrez le premier nombre : ")
nombre2 = input("Entrez le deuxième nombre : ")

# La méthode isnumeric() retourne True si la chaîne contient uniquement des chiffres.
# Exemples :
# "123".isnumeric() -> True
# "12a".isnumeric() -> False
# "-5".isnumeric() -> False (car le signe "-" n'est pas un chiffre)
# "3.14".isnumeric() -> False (le point n'est pas un chiffre)

# Vérification que ce sont bien des nombres
if not (nombre1.isnumeric() and nombre2.isnumeric()):
    raise ValueError("Les deux valeurs doivent être des nombres entiers positifs.")

# Conversion en entier
nombre1 = int(nombre1)
nombre2 = int(nombre2)

# Demande de l'opération
operation = input("Entrez l'opération (+, -, * ou /) : ")

# Vérification de l'opération
if operation not in ["+", "-", "*", "/"]:
    raise ValueError("Opération invalide. Utilisez uniquement +, -, * ou /.")

# Calcul du résultat
if operation == "+":
    resultat = nombre1 + nombre2
elif operation == "-":
    resultat = nombre1 - nombre2
elif operation == "*":
    resultat = nombre1 * nombre2
elif operation == "/":
    if nombre2 == 0:
        raise ZeroDivisionError("Impossible de diviser par zéro.")
    else:
        resultat = round(nombre1 / nombre2, 2)

# Affichage du résultat
print(f"Résultat : {resultat}")
