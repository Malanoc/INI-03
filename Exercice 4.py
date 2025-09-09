# ==============================================================
#  Auteur        : Marc Schilter
#  Date création : 19.08.2025
#  Dernière modif: 02.09.2025
#  Présentation  : Ce programme demande un nombre réel à
#                  l’utilisateur et affiche son arrondi inférieur
#                  (floor) ainsi que son arrondi supérieur (ceil)
#                  à l’aide du module math.
#  Encodage      : UTF-8
#  Version       : 1.0
# ==============================================================


import math  # pour floor() et ceil()


# Définition d'une fonction qui affiche les arrondis
def afficher_arrondis(nombre):
    arrondi_inf = math.floor(nombre)  # Arrondi inférieur
    arrondi_sup = math.ceil(nombre)  # Arrondi supérieur

    print(f"Nombre saisi : {nombre}")
    print(f"Arrondi inférieur : {arrondi_inf}")
    print(f"Arrondi supérieur : {arrondi_sup}")


# Programme principal
x = float(input("Entrez un nombre réel : "))
afficher_arrondis(x)
