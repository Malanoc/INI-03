# ==============================================================
#  Auteur        : Marc Schilter
#  Date création : 02.09.2025
#  Dernière modif : 02.09.2025
#  Présentation : Demande à l’utilisateur une liste de nombres
#                  séparés par des virgules (ex. "1,2,3,4"),
#                  la découpe avec split en une liste de chaînes,
#                  convertit chaque élément en entier via une
#                  boucle, puis calcule et affiche la somme, la
#                  moyenne et le nombre d’éléments strictement
#                  supérieurs à la moyenne.
#  Encodage : UTF-8
#  Version       : 1.0
# ==============================================================

# 1) Saisie : une chaîne contenant des nombres séparés par des virgules
nombres = input('Entrez des nombres séparés par des virgules (ex: "1,2,3,4") : ')

# 2) Transformation en liste de chaînes
# La méthode str.split(sep) découpe une chaîne en sous-chaînes en utilisant le séparateur donné.
# Ici, sep = "," : "1,2,3,4".split(",") -> ["1", "2", "3", "4"]
# Remarque : split ne supprime pas les espaces autour des éléments ; on fera donc un strip() plus bas.
liste = nombres.split(",")

# 3) Conversion en entiers avec une BOUCLE (un par un)
liste_entiers = []
for element in liste:
    element_nettoye = element.strip()  # enlève les espaces inutiles autour
    # On tente de convertir chaque élément en entier ; si échec, on lève une erreur explicite
    try:
        entier = int(element_nettoye)
    except ValueError:
        raise ValueError(f"Élément invalide : '{element}'. Assurez-vous d’entrer uniquement des entiers séparés par des virgules.")
    liste_entiers.append(entier)

# Gestion du cas liste vide (si l’utilisateur a entré une chaîne vide, par exemple)
if len(liste_entiers) == 0:
    raise ValueError("Liste vide : veuillez fournir au moins un nombre.")

# 4) Calculs
somme = sum(liste_entiers)
moyenne = somme / len(liste_entiers)

# 5) Comptage des éléments strictement supérieurs à la moyenne
nb_superieurs = 0
for n in liste_entiers:
    if n > moyenne:
        nb_superieurs += 1

# 6) Affichages
print(f"Liste saisie (entiers) : {liste_entiers}")
print(f"Somme : {somme}")
print(f"Moyenne : {moyenne}")
print(f"Nombre d’éléments > moyenne : {nb_superieurs}")
