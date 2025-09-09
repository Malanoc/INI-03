# ==============================================================
#  Auteur        : Marc Schilter
#  Date création : 19.08.2025
#  Dernière modif: 02.09.2025
#  Présentation  : Ce programme demande à l’utilisateur de saisir
#                  deux nombres entiers, calcule leur somme, puis
#                  affiche le résultat à l’écran.
#  Encodage : UTF-8
#  Version       : 1.0
# ==============================================================


# Demande à l'utilisateur de saisir un nombre
# input() lit une valeur sous forme de texte (string)
# int() convertit ce texte en entier
x = int(input("Entrez un nombre:"))

# Même chose pour un deuxième nombre
y = int(input("Entrez un autre nombre:"))

# On calcule la somme des deux nombres saisis
somme = x + y

# On affiche le résultat avec une f-string
# Les accolades { } permettent d'insérer les valeurs des variables directement dans la phrase
print(f"La somme de {x} et {y} est {somme}.")





