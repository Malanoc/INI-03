# ==============================================================
#  Auteur        : Marc Schilter
#  Date création : 19.08.2025
#  Dernière modif: 02.09.2025
#  Présentation  : Ce programme demande deux nombres réels à
#                  l’utilisateur et calcule leurs opérations
#                  arithmétiques de base : somme, différence,
#                  produit et quotient. Une vérification empêche
#                  la division par zéro.
#  Encodage      : UTF-8
#  Version       : 1.0
# ==============================================================


# 1. Demander deux nombres réels (float) à l'utilisateur
x = float(input("Entrez le premier nombre réel : "))
y = float(input("Entrez le deuxième nombre réel : "))

# 2. Calculs
somme = x + y
difference = x - y
produit = x * y

# Vérifier si y n'est pas zéro avant la division
if y != 0:
    quotient = x / y
else:
    quotient = "Impossible (division par zéro)"

# 3. Affichage
print(f"La somme de {x} et {y} est : {somme}")
print(f"La différence de {x} et {y} est : {difference}")
print(f"Le produit de {x} et {y} est : {produit}")
print(f"Le quotient de {x} et {y} est : {quotient}")
