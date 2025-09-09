# ==============================================================
#  Auteur        : Marc Schilter
#  Date création : 26.08.2025
#  Dernière modif: 02.09.2025
#  Présentation  : Ce programme illustre la manipulation d’une
#                  liste en Python. Il crée une liste de fruits,
#                  ajoute et supprime des éléments, modifie une
#                  valeur existante, affiche sa longueur, trie la
#                  liste par ordre alphabétique et affiche le
#                  résultat final.
#  Encodage      : UTF-8
#  Version       : 1.0
# ==============================================================


# 2. Créer une liste de fruits
fruits = ["pomme", "banane", "orange"]

# 3. Ajouter "kiwi"
fruits.append("kiwi")

# 4. Supprimer "orange"
fruits.remove("orange")
# Affichage de la liste après la suppression de orange
print(fruits)

# 5. Modifier le deuxième élément (index 1) en "ananas"
fruits[1] = "ananas"

# 6. Afficher la longueur de la liste
print("Longueur de la liste:", len(fruits))

# 7. Trier la liste par ordre alphabétique
fruits.sort()

# 8. Afficher la liste finale
print("Liste des fruits:", fruits)