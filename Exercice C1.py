# ==============================================================
#  Auteur        : Marc Schilter
#  Date création : 02.09.2025
#  Dernière modif : 02.09.2025
#  Présentation : Calcule deux sommes arithmétiques :
#                    1) 1 + 2 + 3 + … + 100
#                    2) 1 + 3 + 5 + … + 99 (nombres impairs)
#                  Implémente le calcul avec sum() et range(),
#                  puis vérifie avec les formules fermées :
#                    - Somme 1..n = n(n+1)/2
#                    - Somme des k premiers impairs = k²
#  Encodage : UTF-8
#  Version       : 1.0
# ==============================================================

# --- Somme 1 + 2 + 3 + … + 100 ---

# range(1, 101) génère 1,2,3,...,100 (le second paramètre est exclusif)
somme_1_100 = sum(range(1, 101))

# Vérification par la formule fermée n(n+1)/2 avec n = 100
n = 100
somme_1_100_formule = n * (n + 1) // 2  # // pour une division entière exacte

# --- Somme 1 + 3 + 5 + … + 99 (impairs) ---

# range(1, 100, 2) génère 1,3,5,...,99 (pas = 2 => uniquement les impairs)
somme_impairs = sum(range(1, 100, 2))

# Vérification : le nombre d’impairs de 1 à 99 est k = 50 => somme = k²
k = (99 + 1) // 2  # compte d’impairs jusqu’à 99
somme_impairs_formule = k * k

# --- Affichage des résultats ---

print(f"Somme 1 + 2 + ... + 100 = {somme_1_100} (formule : {somme_1_100_formule})")
print(f"Somme 1 + 3 + 5 + ... + 99 = {somme_impairs} (formule : {somme_impairs_formule})")

# (optionnel) asserts pour garantir l’égalité calcul ↔ formule
assert somme_1_100 == somme_1_100_formule
assert somme_impairs == somme_impairs_formule
