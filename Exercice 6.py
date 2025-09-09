# ==============================================================
#  Auteur        : Marc Schilter
#  Date création : 26.08.2025
#  Dernière modif: 02.09.2025
#  Présentation  : Ce programme demande une chaîne de caractères
#                  à l’utilisateur, affiche sa longueur puis, si
#                  elle contient au moins deux caractères, permute
#                  le premier et le dernier caractère. Sinon, un
#                  message indique que la permutation est impossible.
#  Encodage      : UTF-8
#  Version       : 1.0
# ==============================================================

# Demander une chaîne à l'utilisateur
ch = input("Entrez une chaîne de caractères : ")

# Afficher la longueur de la chaîne
print(f"La chaîne contient {len(ch)} caractères.")

# Vérifier que la chaîne a au moins 2 caractères pour pouvoir permuter
if len(ch) > 1:
    # Permuter le premier et le dernier caractère
    nouvelle_chaine = ch[-1] + ch[1:-1] + ch[0]
    print("Nouvelle chaîne après permutation :", nouvelle_chaine)
else:
    print("Impossible de permuter : la chaîne est trop courte.")
