# ==============================================================
#  Auteur        : Marc Schilter
#  Date création : 02.09.2025
#  Dernière modif : 02.09.2025
#  Présentation : Calcule le nombre minimal de plis nécessaires
#                  pour qu’une feuille de papier de 0,1 mm
#                  d’épaisseur dépasse la hauteur de la tour Eiffel
#                  (324 m). À chaque pli, l’épaisseur est doublée.
#                  Le programme effectue le calcul par doublement
#                  successif (boucle) et vérifie le résultat avec
#                  une formule logarithmique.
#  Encodage : UTF-8
#  Version       : 1.0
# ==============================================================

from math import log2, ceil

# ---------------------------
# PARAMÈTRES DU PROBLÈME
# ---------------------------
epaisseur_initiale_mm = 0.1      # épaisseur de la feuille en millimètres
hauteur_cible_m = 324.0          # hauteur à dépasser (tour Eiffel) en mètres

# Conversion d’unités :
# 1 mm = 0,001 m  ->  0,1 mm = 0,1 * 0,001 = 0,0001 m
epaisseur_initiale_m = epaisseur_initiale_mm * 1e-3

# ---------------------------
# MÉTHODE 1 : DOUBLEMENT SUCCESSIF (BOUCLE)
# ---------------------------
# Idée : on part de l’épaisseur initiale, on compte combien de fois
# on doit la doubler (folds += 1) pour dépasser 'hauteur_cible_m'.
epaisseur = epaisseur_initiale_m
folds = 0
while epaisseur <= hauteur_cible_m:
    epaisseur *= 2
    folds += 1

print("=== Méthode boucle (doublements successifs) ===")
print(f"Nombre minimal de plis : {folds}")
print(f"Épaisseur obtenue      : {epaisseur:.6f} m (cible : {hauteur_cible_m:.2f} m)")

# ---------------------------
# MÉTHODE 2 : FORMULE (LOG BASE 2)
# ---------------------------
# On veut  epaisseur_initiale_m * 2^n > hauteur_cible_m
# <=> 2^n > hauteur_cible_m / epaisseur_initiale_m
# <=>  n > log2(hauteur_cible_m / epaisseur_initiale_m)
# Le plus petit entier n qui satisfait l’inégalité est le plafond (ceil) de ce strict >
ratio = hauteur_cible_m / epaisseur_initiale_m
n_formule = ceil(log2(ratio))  # plus petit entier tel que 2^n >= ratio

# Vérification croisée
print("\n=== Méthode formule (logarithme base 2) ===")
print(f"Nombre minimal de plis (théorique) : {n_formule}")

# Optionnel : assert de cohérence entre les deux approches
assert folds == n_formule, "Les deux méthodes devraient donner le même résultat."
