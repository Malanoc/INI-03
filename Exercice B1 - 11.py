# ==============================================================
#  Auteur        : Marc Schilter
#  Date création : 02.09.2025
#  Dernière modif: 02.09.2025
#  Présentation  : Ce programme implémente une calculatrice simple
#                  utilisant une structure de choix (match-case).
#                  L’utilisateur saisit deux nombres entiers positifs
#                  ainsi qu’une opération (+, -, * ou /). Le programme
#                  effectue le calcul, gère la division par zéro et
#                  affiche le résultat.
#  Encodage      : UTF-8
#  Version       : 1.0
# ==============================================================


# Demande à l'utilisateur deux nombres
nombre1 = input("Entrez le premier nombre : ")
nombre2 = input("Entrez le deuxième nombre : ")

# Vérification avec isnumeric()
if not (nombre1.isnumeric() and nombre2.isnumeric()):
    raise ValueError("Les deux valeurs doivent être des nombres entiers positifs.")

# Conversion en entier
nombre1 = int(nombre1)
nombre2 = int(nombre2)

# Demande de l'opération
operation = input("Entrez l'opération (+, -, * ou /) : ")

# Structure de choix (match-case)
match operation:
    case "+":
        resultat = nombre1 + nombre2
    case "-":
        resultat = nombre1 - nombre2
    case "*":
        resultat = nombre1 * nombre2
    case "/":
        if nombre2 == 0:
            raise ZeroDivisionError("Impossible de diviser par zéro.")
        resultat = round(nombre1 / nombre2, 2)
    case _:
        raise ValueError("Opération invalide. Utilisez uniquement +, -, * ou /.")

# Affichage du résultat
print(f"Résultat : {resultat}")
