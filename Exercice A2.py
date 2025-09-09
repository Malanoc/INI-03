# ==============================================================
#  Auteur        : Marc Schilter
#  Date création : 19.08.2025
#  Dernière modif: 02.09.2025
#  Présentation  : Ce programme illustre l’utilisation de
#                  variables et de f-strings en Python. Il
#                  définit un nom et un âge, puis affiche un
#                  message personnalisé. Un second affichage
#                  montre comment effectuer un calcul directement
#                  à l’intérieur de la f-string.
#  Encodage      : UTF-8
#  Version       : 1.0
# ==============================================================


# On définit une variable 'nom' contenant une chaîne de caractères
nom = "Marc"

# On définit une variable 'age' contenant un entier
age = 31

# On utilise une f-string pour afficher le nom et l'âge
print(f"je m'appelle {nom} et j'ai {age} ans")

# On utilise encore une f-string mais on ajoute 10 à l'âge directement dans l'expression
print(f"Je m'appelle {nom} et j'ai {age+10} ans maintenant")

