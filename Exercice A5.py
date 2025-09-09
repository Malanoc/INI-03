# ==============================================================
#  Auteur        : Marc Schilter
#  Date création : 26.08.2025
#  Dernière modif: 02.09.2025
#  Présentation  : Ce programme illustre la manipulation d’un
#                  dictionnaire en Python. Il crée un dictionnaire
#                  associant des fruits à leurs couleurs, ajoute
#                  une nouvelle entrée, accède et modifie une
#                  valeur, affiche les clés et valeurs, supprime
#                  une entrée, puis affiche le dictionnaire mis à jour.
#  Encodage      : UTF-8
#  Version       : 1.0
# ==============================================================


# 2. Créer un dictionnaire avec des fruits et leurs couleurs
fruits = {"pomme": "rouge",
          "banane": "jaune",
          "orange": "orange"
          }
# On aurait aussi pu faire:  fruits = dict(pomme="rouge", banane="jaune", orange="orange")

# 3. Ajouter "kiwi" : "vert"
fruits["kiwi"] = "vert"

# 4. Accéder à la valeur de "banane" et la stocker
couleur_banane = fruits["banane"]

# 5. Modifier la valeur associée à "pomme"
fruits["pomme"] = "vert"
# Afficher les clés.
print("Clés dans le dictionnaire:", fruits.keys())
# Afficher les valeurs des différentes clés
print("Valeurs dans le dictionnaire:", fruits.values())

# 6. Supprimer la clé "banane"
del fruits["banane"]

# 7. Afficher les clés restantes
print("Clés restantes dans le dictionnaire:", fruits.keys())

# 8. Afficher les valeurs des différentes clés
print("Valeurs restantes dans le dictionnaire:", fruits.values())
