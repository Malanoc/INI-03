# ==============================================================
#  Auteur        : Marc Schilter
#  Date création : 02.09.2025
#  Dernière modif : 02.09.2025
#  Présentation : Calcule le salaire horaire à partir d’un salaire
#                  annuel et d’un nombre d’heures hebdomadaires.
#                  Le calcul se fait en 3 étapes :
#                    1) salaire mensuel = salaire annuel / 12
#                    2) salaire hebdomadaire = salaire mensuel / 4 (hypothèse : 4 sem./mois)
#                    3) salaire horaire = salaire hebdomadaire / heures_travaillées
#                  Les heures doivent être > 0. Les saisies tolèrent la virgule
#                  comme séparateur décimal. L’affichage est arrondi à 2 décimales.
#  Encodage : UTF-8
#  Version       : 1.0
# ==============================================================

# ---------------------------
# FONCTIONS DE CALCUL
# ---------------------------

def salaire_mensuel(salaire_annuel: float) -> float:
    """
    Convertit un salaire annuel en salaire mensuel.

    Paramètres
    ----------
    salaire_annuel : float
        Salaire annuel brut/net (même unité que la sortie), en CHF.

    Retour
    ------
    float
        Salaire mensuel correspondant (CHF).

    Note
    ----
    On divise par 12 mois EXACTS (pas de prorata).
    """
    return salaire_annuel / 12


def salaire_hebdomadaire(salaire_mensuel_val: float) -> float:
    """
    Convertit un salaire mensuel en salaire hebdomadaire.

    Paramètres
    ----------
    salaire_mensuel_val : float
        Salaire mensuel en CHF.

    Retour
    ------
    float
        Salaire hebdomadaire (CHF).

    Hypothèse importante
    --------------------
    On considère 4 semaines par mois (≈ 48 semaines/an), ce qui est
    une simplification. Si l’on voulait être plus précis, on pourrait
    utiliser 52/12 ≈ 4.333... mais l’énoncé impose /4.
    """
    return salaire_mensuel_val / 4


def salaire_horaire(salaire_hebdo: float, heures_travaillees: float) -> float:
    """
    Calcule le salaire horaire à partir d’un salaire hebdomadaire.

    Paramètres
    ----------
    salaire_hebdo : float
        Salaire hebdomadaire en CHF.
    heures_travaillees : float
        Nombre d’heures travaillées par semaine. Doit être > 0.

    Retour
    ------
    float
        Salaire horaire (CHF/h).

    Exceptions
    ----------
    ValueError
        Si heures_travaillees <= 0 (division par zéro ou non-sens économique).

    Remarque
    --------
    Le résultat renvoyé n’est PAS arrondi ; on arrondit uniquement à l’affichage
    afin de conserver la précision dans d’éventuels calculs ultérieurs.
    """
    if heures_travaillees <= 0:
        raise ValueError("Le nombre d'heures travaillées par semaine doit être strictement positif (> 0).")
    return salaire_hebdo / heures_travaillees


# ---------------------------
# PROGRAMME PRINCIPAL
# ---------------------------

# Saisi utilisateur :
# – On autorise la virgule pour le séparateur décimal (ex. "85000,50"),
#   que l’on convertit en point pour float().
# - strip() enlève les espaces parasites avant/après la saisie.
annuel_str = input("Entrez votre salaire annuel (en CHF) : ").strip().replace(",", ".")
heures_str = input("Entrez le nombre d'heures travaillées par semaine : ").strip().replace(",", ".")

# Conversion en float :
# - Si la saisie n’est pas un nombre, float() lèvera ValueError (normal en contexte exercice).
annuel = float(annuel_str)
heures = float(heures_str)

# Enchaînement des calculs via les fonctions dédiées (séparation claire des responsabilités) :
mensuel = salaire_mensuel(annuel)               # étape 1 : annuel → mensuel
hebdo = salaire_hebdomadaire(mensuel)           # étape 2 : mensuel → hebdomadaire
horaire = salaire_horaire(hebdo, heures)        # étape 3 : hebdomadaire / heures

# Affichage :
# – Arrondi à 2 décimales pour la lisibilité (format monétaire).
print(f"Votre salaire horaire est de {horaire:.2f} CHF")
