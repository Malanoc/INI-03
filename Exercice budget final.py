# ==============================================================
#  Auteur        : Marc Schilter
#  Date création : 02.09.2025
#  Dernière modif : 02.09.2025
#  Présentation : Gestionnaire de budget en mode console avec
#                  menu interactif. Le programme permet de définir
#                  un budget initial, d’ajouter des articles (nom
#                  + prix), d’afficher le total des dépenses, de
#                  consulter le solde restant et d’appliquer une
#                  réduction au total des dépenses. Les entrées
#                  sont validées (pas de valeurs négatives) et la
#                  logique est organisée en fonctions.
#  Encodage : UTF-8
#  Version       : 1.0
# ==============================================================

# -------------------------
# FONCTIONS UTILITAIRES
# -------------------------

from typing import NoReturn

# Type utilitaire pour documenter les éléments de dépense :
# Un "article" est un tuple (nom, prix) où nom est une str et prix un float > 0
Article = tuple[str, float]


def _unreachable() -> NoReturn:
    """
    Fonction sentinelle : indique explicitement aux analyseurs de type
    (pyright/mypy) qu'on n'atteint jamais ce point d'exécution.

    Pourquoi ? Dans les fonctions avec `while True : ... return ... ',
    certains analyseurs restent prudents et considèrent qu'on pourrait
    sortir de la boucle sans `return'. Appeler `_unreachable()` après la
    boucle élimine cet avertissement en marquant la fin comme impossible.
    """
    raise RuntimeError("Unreachable")


def demander_float_positif(message: str) -> float:
    """
    Demande à l'utilisateur une valeur numérique **>= 0** et ne rend la main
    que lorsqu'une saisie correcte est fournie.

    Étapes :
    1) On lit l'entrée utilisateur en texte.
    2) On remplace la virgule par un point pour accepter '3,5' (confort).
    3) On tente de convertir en float ; en cas d'échec, on réessaye.
    4) On vérifie que la valeur est **positive ou nulle** (>= 0).
       - Si négative, on affiche un message et on redemande.

    Paramètres
    ----------
    message : str
        Le prompt affiché à l'utilisateur.

    Retour
    ------
    float
        La valeur saisie, garantie valide (>= 0).
    """
    while True:
        valeur = input(message).strip().replace(",", ".")
        try:
            x = float(valeur)
            if x < 0:
                print("Erreur : la valeur ne peut pas être négative. Réessayez.")
                continue
            return x
        except ValueError:
            print("Entrée invalide : veuillez saisir un nombre. Réessayez.")
    _unreachable()


def demander_float_strictement_positif(message: str) -> float:
    """
    Demande à l'utilisateur une valeur numérique **> 0** (strictement positive).

    Fonctionnement :
     – Réutilise `demander_float_positif` pour obtenir une valeur >= 0.
    - Si la valeur vaut 0, on explique l'erreur et on redemande.
    - Retourne seulement une valeur strictement > 0.

    Paramètres
    ----------
    message : str
        Le prompt affiché à l'utilisateur.

    Retour
    ------
    float
        La valeur saisie, strictement positive (> 0).
    """
    while True:
        x = demander_float_positif(message)
        if x == 0:
            print("Erreur : la valeur doit être strictement positive. Réessayez.")
            continue
        return x
    _unreachable()


def demander_choix_menu(min_option: int, max_option: int) -> int:
    """
    Lit un entier correspondant à un choix de menu dans un intervalle inclusif.

    Règles :
     – On exige une saisie constituée uniquement de chiffres (isdigit).
    - On convertit en int et on vérifie que `min_option <= choix <= max_option'.
    - On boucle tant que la saisie n'est pas valide.

    Paramètres
    ----------
    min_option : int
        Borne inférieure (incluse) des choix acceptés.
    max_option : int
        Borne supérieure (incluse) des choix acceptés.

    Retour
    ------
    int
        Le numéro d'option validé.
    """
    while True:
        choix = input("Votre choix : ").strip()
        if not choix.isdigit():
            print("Veuillez entrer un numéro d’option valide.")
            continue
        choix_int = int(choix)
        if not (min_option <= choix_int <= max_option):
            print(f"Veuillez choisir un numéro entre {min_option} et {max_option}.")
            continue
        return choix_int
    _unreachable()


def total_depenses(articles: list[Article]) -> float:
    """
    Calcule la somme des prix de tous les articles.

    Implémentation :
     – On itère sur la liste d'articles (nom, prix) et on additionne uniquement les prix.
    - Utilise une compréhension de générateur pour la lisibilité et l'efficacité.

    Paramètres
    ----------
    articles : list[Article]
        Liste de tuples (nom, prix) représentant les dépenses.

    Retour
    ------
    float
        Total des dépenses.
    """
    return sum(prix for _, prix in articles)


def afficher_menu() -> None:
    """
    Affiche le menu principal.

    Remarque : aucune logique ici, seulement l'affichage formaté.
    """
    print("\n--- Gestionnaire de Budget ---")
    print("1. Définir le budget initial")
    print("2. Ajouter un article")
    print("3. Afficher le total des dépenses")
    print("4. Afficher le solde restant")
    print("5. Appliquer une réduction")
    print("6. Quitter")


# -------------------------
# FONCTIONS MÉTIER
# -------------------------

def definir_budget() -> float:
    """
    Demande et retourne le budget initial (valeur >= 0).

    Détails :
     – S'appuie sur `demander_float_positif` pour sécuriser la saisie.
    - Affiche ensuite une confirmation utilisateur.

    Retour
    ------
    float
        Le budget validé.
    """
    budget = demander_float_positif("Entrez votre budget total en CHF : ")
    print(f"Budget défini à {budget:.2f} CHF.")
    return budget


def ajouter_article(articles: list[Article]) -> None:
    """
    Ajoute un nouvel article (nom, prix) à la liste des dépenses.

    Étapes :
    1) Demander le nom ; rejeter les chaînes vides (boucle jusqu'à non vide).
    2) Demander un prix strictement positif avec `demander_float_strictement_positif'.
    3) Ajouter le tuple (nom, prix) à la liste.
    4) Confirmer l'ajout à l'utilisateur.

    Effets de bord :
     – Modifie la liste `articles` passée en paramètre (append).
    """
    nom = input("Nom de l'article : ").strip()
    while not nom:
        print("Le nom ne peut pas être vide.")
        nom = input("Nom de l'article : ").strip()

    prix = demander_float_strictement_positif(f"Prix de '{nom}' en CHF : ")
    articles.append((nom, prix))
    print(f"Article '{nom}' ajouté avec un prix de {prix:.2f} CHF.")


def afficher_total(articles: list[Article]) -> None:
    """
    Calcule et affiche le total courant des dépenses.

    - Utilise `total_depenses` pour isoler le calcul.
    - Affiche le résultat formaté à deux décimales.
    """
    total = total_depenses(articles)
    print(f"Total des dépenses : {total:.2f} CHF.")


def afficher_solde(budget: float, articles: list[Article]) -> None:
    """
    Calcule et affiche le solde (budget — total des dépenses).

    Cas particulier :
     – Si `budget == 0.0', on considère qu'aucun budget n'a été défini,
      on informe l'utilisateur et on sort.

    Paramètres
    ----------
    budget : float
        Budget actuel (0.0 signale "non défini").
    articles : list[Article]
        Liste des dépenses.
    """
    if budget == 0.0:
        print("Aucun budget défini pour le moment. Définissez d’abord un budget (option 1).")
        return
    total = total_depenses(articles)
    solde = budget - total
    print(f"Solde restant : {solde:.2f} CHF.")


def appliquer_reduction(budget: float, articles: list[Article]) -> None:
    """
    Applique une réduction sur le total des dépenses et affiche les montants.

    Comportement :
     – Vérifie d'abord la présence d'articles et de budget (> 0.0).
    - Demande le montant de la réduction (>= 0).
    - Si la réduction dépasse le total, elle est **plafonnée** au total (pas de négatif).
    - Calcule `total_apres = total — reduction` puis `solde_apres = budget — total_apres'.
    - Affiche un résumé des calculs.

    Remarque importante :
     – Cette fonction **n'altère pas** la liste `articles` : elle illustre le calcul avec réduction,
      sans supprimer/éditer de dépenses existantes.
    """
    if not articles:
        print("Aucune dépense enregistrée. Ajoutez d’abord des articles (option 2).")
        return

    if budget == 0.0:
        print("Aucun budget défini. Définissez d’abord un budget (option 1).")
        return

    total = total_depenses(articles)
    print(f"Total des dépenses : {total:.2f} CHF.")
    reduction = demander_float_positif("Entrez le montant de la réduction en CHF : ")

    if reduction > total:
        print("Attention : la réduction dépasse le total des dépenses. Elle sera plafonnée au total.")
        reduction = total

    total_apres = total - reduction
    solde_apres = budget - total_apres

    print(f"Total après réduction : {total_apres:.2f} CHF.")
    print(f"Solde restant après réduction : {solde_apres:.2f} CHF.")


# -------------------------
# PROGRAMME PRINCIPAL
# -------------------------

def main() -> None:
    """
    Point d'entrée du programme.

    Structure :
     – Initialise `budget` à 0.0 (sentinelle "pas encore défini").
    - Initialise la liste `articles` vide.
    - Boucle infinie d'affichage du menu :
        1) Définir le budget initial
        2) Ajouter un article
        3) Afficher le total des dépenses
        4) Afficher le solde restant
        5) Appliquer une réduction
        6) Quitter
      → Chaque choix appelle la fonction dédiée (séparation claire des responsabilités).
      → L'option 6 casse la boucle et termine proprement.
    """
    budget: float = 0.0
    articles: list[Article] = []

    while True:
        afficher_menu()
        choix = demander_choix_menu(1, 6)

        if choix == 1:
            budget = definir_budget()

        elif choix == 2:
            ajouter_article(articles)

        elif choix == 3:
            afficher_total(articles)

        elif choix == 4:
            afficher_solde(budget, articles)

        elif choix == 5:
            appliquer_reduction(budget, articles)

        elif choix == 6:
            print("Merci d'avoir utilisé le gestionnaire de budget. À bientôt !")
            break


if __name__ == "__main__":
    main()
