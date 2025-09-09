# ==============================================================
#  Auteur        : Marc Schilter
#  Date création : 26.08.2025
#  Dernière modif: 02.09.2025
#  Présentation  : Ce script regroupe plusieurs fonctions de
#                  traitement de chaînes : comptage des minuscules,
#                  majuscules, chiffres et symboles, réorganisation
#                  par catégories, calcul de la somme et de la
#                  moyenne des chiffres, comptage des occurrences,
#                  inversion de la chaîne et recherche de la
#                  dernière position d’une sous-chaîne. Un bloc de
#                  tests applique chaque fonction à 'chaine01' et
#                  affiche les résultats.
#  Encodage : UTF-8
#  Version       : 1.0
# ==============================================================


chaine01 = "P@#ynMo@HameD26atˆ&i5ve"

# 1. Fonction qui compte minuscules, majuscules, chiffres et symboles
def compter_categories(chaine):
    """
    Compte le nombre de caractères de quatre catégories dans une chaîne :
      - lettres minuscules (a–z)
      - lettres majuscules (A–Z)
      - chiffres (0–9)
      - symboles (tout le reste : espaces, ponctuation, etc.)

    Paramètres
    ----------
    chaine : str
        La chaîne à analyser.

    Retour
    ------
    tuple[int, int, int, int]
        (nb_minuscules, nb_majuscules, nb_chiffres, nb_symboles)

    Notes
    -----
    - .islower() / .isupper() / .isdigit() testent la nature du caractère.
    - Ordre de priorité via if/elif : un caractère correspond à une seule catégorie.
    - Complexité : O(n) où n = len(chaine).
    """
    minuscules = majuscules = chiffres = symboles = 0
    for c in chaine:
        if c.islower():          # True si c est une lettre minuscule
            minuscules += 1
        elif c.isupper():        # True si c est une lettre majuscule
            majuscules += 1
        elif c.isdigit():        # True si c est un chiffre
            chiffres += 1
        else:                    # Sinon : symbole (ponctuation, espace, etc.)
            symboles += 1
    return minuscules, majuscules, chiffres, symboles


# 2. Réorganiser la chaîne : minuscules → majuscules → chiffres → symboles
def reorganiser(chaine):
    """
    Réorganise les caractères de la chaîne en concaténant, dans cet ordre :
      1) toutes les lettres minuscules,
      2) toutes les lettres majuscules,
      3) tous les chiffres,
      4) tous les symboles (caractères non alphanumériques).

    Paramètres
    ----------
    chaine : str
        La chaîne d’entrée.

    Retour
    ------
    str
        Nouvelle chaîne réordonnée.

    Notes
    -----
    - Les compréhensions de liste filtrent chaque catégorie.
    - ''.join([...]) assemble rapidement les segments.
    - .isalnum() est True pour lettres/chiffres → on inverse (not ...) pour capter les symboles.
    - L’ordre relatif des caractères à l’intérieur de chaque catégorie est conservé (stable).
    """
    minuscules = ''.join([c for c in chaine if c.islower()])
    majuscules = ''.join([c for c in chaine if c.isupper()])
    chiffres   = ''.join([c for c in chaine if c.isdigit()])
    symboles   = ''.join([c for c in chaine if not c.isalnum()])
    return minuscules + majuscules + chiffres + symboles


# 3. Somme et moyenne des chiffres
def somme_moyenne_chiffres(chaine):
    """
    Extrait tous les chiffres présents dans la chaîne, les convertit en entiers
    puis calcule leur somme et leur moyenne.

    Paramètres
    ----------
    chaine : str
        La chaîne d’entrée.

    Retour
    ------
    tuple[int, float]
        (somme_des_chiffres, moyenne_des_chiffres)
        Si aucun chiffre n’est présent, retourne (0, 0).

    Notes
    -----
    - Les caractères non numériques sont ignorés.
    - On évite la division par zéro : si la liste est vide, on retourne (0, 0).
    """
    chiffres = [int(c) for c in chaine if c.isdigit()]
    if chiffres:
        return sum(chiffres), sum(chiffres) / len(chiffres)
    else:
        return 0, 0


# 4. Compter occurrences de tous les caractères
def compter_occurrences(chaine):
    """
    Compte le nombre d’occurrences de chaque caractère de la chaîne.

    Paramètres
    ----------
    chaine : str

    Retour
    ------
    dict[str, int]
        Dictionnaire {caractere: compteur}.

    Notes
    -----
    - occ.get(c, 0) retourne 0 si c n’existe pas encore dans le dict, puis on incrémente.
    - Équivalent moderne possible : collections.Counter(chaine).
    - Complexité : O(n).
    """
    occ = {}
    for c in chaine:
        occ[c] = occ.get(c, 0) + 1
    return occ


# 5. Inverser la chaîne
def inverser(chaine):
    """
    Retourne la chaîne inversée.

    Paramètres
    ----------
    chaine : str

    Retour
    ------
    str
        La chaîne renversée (ex. "Python" -> "nohtyP").

    Détails
    -------
    - Slicing [::-1] : start/stop implicites, pas = -1 → parcours de droite à gauche.
    - Solution idiomatique et très rapide en Python.
    """
    return chaine[::-1]


# 6. Trouver la dernière position de "ˆ&i"
def derniere_position(chaine, sous_chaine):
    """
    Donne l’indice de la **dernière** occurrence d’une sous-chaîne dans la chaîne.

    Paramètres
    ----------
    chaine : str
    sous_chaine : str

    Retour
    ------
    int
        Index de début de la dernière occurrence, ou -1 si introuvable.

    Notes
    -----
    - str.rfind(sous_chaine) parcourt depuis la fin et renvoie l’index de la
      dernière correspondance (ou -1 si non trouvée).
    """
    return chaine.rfind(sous_chaine)  # rfind retourne la dernière occurrence



# -------------------------
# Tests des fonctions
# -------------------------

# 1. Test de la fonction compter_categories
# La fonction retourne un tuple de 4 valeurs dans un ordre précis :
# (nombre de minuscules, nombre de majuscules, nombre de chiffres, nombre de symboles).
#
# Lors de l'affectation :
# - la 1ère valeur du tuple est stockée dans la variable minu
# - la 2ème valeur dans maj
# - la 3ème valeur dans chif
# - la 4ème valeur dans symb
#
# L'association ne dépend pas du nom des variables, mais uniquement de l'ordre
# des valeurs renvoyées par la fonction.
minu, maj, chif, symb = compter_categories(chaine01)
print(f"Minuscules: {minu}, Majuscules: {maj}, Chiffres: {chif}, Symboles: {symb}")

# 2. Test de la fonction reorganiser
# Cette fonction (probablement) réorganise les caractères de la chaîne (par exemple : mettre les majuscules, minuscules, chiffres et symboles dans un ordre précis).
print("Chaîne réorganisée :", reorganiser(chaine01))

# 3. Test de la fonction somme_moyenne_chiffres
# Cette fonction calcule la somme et la moyenne des chiffres présents dans la chaîne.
# On récupère deux résultats (somme, moyenne) et on les affiche.
somme, moyenne = somme_moyenne_chiffres(chaine01)
print(f"Somme des chiffres : {somme}, Moyenne : {moyenne}")

# 4. Test de la fonction compter_occurrences
# Cette fonction retourne (probablement) un dictionnaire ou une structure contenant le nombre d'occurrences de chaque caractère de la chaîne.
print("Occurrences :", compter_occurrences(chaine01))

# 5. Test de la fonction inverser
# Cette fonction retourne la chaîne passée en paramètre, mais inversée (ex : "Python" → "nohtyP").
print("Chaîne inversée :", inverser(chaine01))

# 6. Test de la fonction derniere_position
# Cette fonction cherche la dernière occurrence d’une sous-chaîne donnée dans la chaîne (ici "ˆ&i").
# Elle retourne sans doute l’indice (position) de cette dernière occurrence.
print("Dernière position de 'ˆ&i' :", derniere_position(chaine01, "ˆ&i"))
