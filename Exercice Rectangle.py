# ==============================================================
#  Auteur        : Marc Schilter
#  Date création : 02.09.2025
#  Dernière modif : 02.09.2025
#  Présentation : Dessine un rectangle de caractères (*) en console
#                  à l’aide de deux boucles for imbriquées.
#                  L’utilisateur saisit la largeur (nb de colonnes)
#                  et la hauteur (nb de lignes). En option, le
#                  rectangle peut-être « creux » : étoiles sur les
#                  bords, espaces à l’intérieur.
#  Encodage : UTF-8
#  Version       : 1.0
# ==============================================================

# ---------------------------
# FONCTIONS DE SAISIE
# ---------------------------

def demander_entier_strictement_positif(message: str) -> int | None:
    """
    Demande un entier strictement positif (> 0) et boucle tant que l’entrée n’est pas valide.
    - strip() : enlève les espaces superflus.
    - isdigit() : contrôle que tous les caractères sont des chiffres (pas de signe, pas de décimales).
    - Conversion finale en int uniquement après validation.
    """
    while True:
        s = input(message).strip()
        if not s.isdigit():
            print("Entrée invalide : veuillez saisir un entier strictement positif (ex: 5).")
            continue
        n = int(s)
        if n <= 0:
            print("La valeur doit être strictement positive (> 0).")
            continue
        return n


def demander_oui_non(message: str) -> bool:
    """
    Demande une réponse oui/non à l’utilisateur.
    - Renvoie True si l’utilisateur répond 'o'/'O'/'y'/'Y', False sinon.
    - Les autres réponses provoquent une re-demande.
    """
    while True:
        rep = input(message).strip().lower()
        if rep in ("o", "y", "oui"):
            return True
        if rep in ("n", "non"):
            return False
        print("Répondez par 'o' (oui) ou 'n' (non).")


# ---------------------------
# FONCTIONS DE DESSIN
# ---------------------------

def dessiner_rectangle_plein(largeur: int, hauteur: int) -> None:
    """
    Dessine un rectangle PLEIN de dimensions hauteur x largeur avec des '*'.
    Implémentation imposée : deux boucles for imbriquées.
      - Boucle extérieure : parcourt les LIGNES (de 0 à hauteur-1).
      - Boucle intérieure : construit chaque COLONNE (de 0 à largeur-1).
    On construit la chaîne d’une ligne caractère par caractère, puis on l’affiche.
    """
    for _ligne in range(hauteur):            # itère sur chaque ligne
        ligne = ""                            # reset de la ligne à construire
        for _col in range(largeur):          # itère sur chaque colonne de la ligne
            ligne += "*"                      # ajoute une étoile à la ligne
        print(ligne)                          # affiche la ligne complète


def dessiner_rectangle_creux(largeur: int, hauteur: int) -> None:
    """
    Dessine un rectangle CREUX :
      - Étoiles sur la première et la dernière ligne,
      - Étoiles sur la première et la dernière colonne,
      - Espaces à l’intérieur.
    Toujours avec deux boucles for imbriquées :
      - i = index de ligne, j = index de colonne.
    Condition « bord » : i ∈ {0, hauteur-1} ou j ∈ {0, largeur-1}.
    Cas limites gérés naturellement (largeur=1 ou hauteur=1 => ligne/colonne d’étoiles).
    """
    for i in range(hauteur):                 # lignes 0 .. hauteur-1
        ligne = ""
        for j in range(largeur):             # colonnes 0 .. largeur-1
            est_bord = (i == 0) or (i == hauteur - 1) or (j == 0) or (j == largeur - 1)
            ligne += "*" if est_bord else " "
        print(ligne)


# ---------------------------
# PROGRAMME PRINCIPAL
# ---------------------------

def main() -> None:
    """
    Orchestration :
      1) Saisie de la largeur (colonnes) et de la hauteur (lignes) en entiers > 0.
      2) Option « creux » (oui/non).
      3) Appel de la fonction de dessin correspondante :
         - plein : dessiner_rectangle_plein
         - creux : dessiner_rectangle_creux
    Remarque : les numéros (1, 2, 3, 4) visibles dans l’énoncé sont des numérotations
               de lignes à titre d’illustration, ils ne sont pas affichés par le programme.
    """
    largeur = demander_entier_strictement_positif("Entrez la largeur (nb de caractères par ligne) : ")
    hauteur = demander_entier_strictement_positif("Entrez la hauteur (nb de lignes) : ")
    creux = demander_oui_non("Voulez-vous un rectangle creux ? (o/n) : ")

    if creux:
        dessiner_rectangle_creux(largeur, hauteur)
    else:
        dessiner_rectangle_plein(largeur, hauteur)


if __name__ == "__main__":
    main()
