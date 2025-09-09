# ==============================================================
#  Auteur        : Marc Schilter
#  Date création : 26.08.2025
#  Dernière modif: 02.09.2025
#  Présentation  : Ce programme demande une chaîne de caractères
#                  à l’utilisateur, recherche la présence de la
#                  lettre 'e' et affiche toutes ses positions
#                  dans la chaîne. S’il n’y a aucun 'e', un
#                  message approprié est affiché.
#  Encodage      : UTF-8
#  Version       : 1.0
# ==============================================================

# Demander une chaîne à l'utilisateur
ch = input("Entrez une chaîne de caractères : ")

# Parcourir la chaîne et chercher la lettre 'e'
trouve = False
for i, caractere in enumerate(ch):  # enumerate() donne l'index et le caractère
    if caractere == 'e':
        print(f"Le caractère 'e' se trouve à la position : {i} dans la chaîne ch")
        trouve = True

# Si aucun 'e' trouvé
if not trouve:
    print("La chaîne ne contient pas la lettre 'e'.")
