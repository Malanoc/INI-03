# ==============================================================
#  Auteur        : Marc Schilter
#  Date création : 26.08.2025
#  Dernière modif: 02.09.2025
#  Présentation  : Ce programme demande une chaîne de caractères
#                  à l’utilisateur et utilise un dictionnaire
#                  pour compter le nombre d’occurrences de chaque
#                  caractère. Les résultats sont ensuite affichés
#                  sous forme de paires caractère → fréquence.
#  Encodage      : UTF-8
#  Version       : 1.0
# ==============================================================


# Demander une chaîne à l'utilisateur
ch = input("Tapez la valeur de ch : ")

# Dictionnaire qui va compter les occurrences : {caractere: nombre}
occurrences = {}

# On parcourt chaque caractère de la chaîne
for caractere in ch:
    # Si le caractère est déjà présent comme clé, on incrémente son compteur
    if caractere in occurrences:
        occurrences[caractere] += 1
    # Sinon, on l'initialise à 1
    else:
        occurrences[caractere] = 1

# On parcourt le dictionnaire des comptes pour afficher les résultats
for caractere, nombre in occurrences.items():
    print(f"Le nombre d’occurrences du caractère '{caractere}' dans la chaîne ch est : {nombre}")

