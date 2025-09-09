# ==============================================================
#  Auteur        : Marc Schilter
#  Date création : 19.08.2025
#  Dernière modif: 02.09.2025
#  Présentation  : Ce programme affiche une phrase, réalise un
#                  calcul arithmétique simple (17 + 35 * 2) en
#                  respectant les priorités opératoires, et
#                  affiche le résultat de deux manières : en
#                  utilisant une variable et directement dans le print.
#  Encodage      : UTF-8
#  Version       : 1.0
# ==============================================================


# Affiche une chaîne de caractères
print("J'apprends le python!")

# On effectue un calcul : 17 + 35 * 2
# La multiplication est prioritaire, donc 35 * 2 = 70
# Puis 17 + 70 = 87
calcul = 17 + 35 * 2

# On affiche la valeur contenue dans la variable 'calcul'
# Cela affichera 87
print(calcul)

# On refait directement le calcul à l'intérieur du print
# Le résultat est le même : 87
print(17 + 35 * 2)
