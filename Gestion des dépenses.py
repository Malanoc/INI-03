# ==============================================================
#  Auteur        : Marc Schilter
#  Date création : 02.09.2025
#  Dernière modif : 02.09.2025
#  Présentation : Série d’exercices progressifs autour d’un
#                  petit scénario de dépenses. Le programme :
#                    1) affiche un message de bienvenue,
#                    2) saisit le nom de l’utilisateur,
#                    3) saisit un budget total (CHF),
#                    4) saisit les prix de 3 articles,
#                    5) calcule les totaux après 2 puis 3 articles,
#                    6) affiche la différence Budget - Total,
#                    7) propose d’appliquer une réduction (montant).
#                  Les saisies tolèrent la virgule comme séparateur
#                  décimal et refusent les valeurs négatives.
#  Encodage : UTF-8
#  Version       : 1.0
# ==============================================================

# ---------------------------
# FONCTIONS D’ENTRÉE/VALIDATION
# ---------------------------

def demander_float_positif(message: str) -> float | None:
    """
    Demande un nombre réel >= 0, en répétant la question tant que
    l’entrée n’est pas valide.
    - Remplace la virgule par un point pour accepter "12,5".
    - Rejette les valeurs négatives par un test booléen (x < 0).
    """
    while True:
        texte = input(message).strip().replace(",", ".")
        try:
            x = float(texte)
            if x < 0:
                print("Erreur : la valeur ne peut pas être négative. Réessayez.")
                continue
            return x
        except ValueError:
            print("Entrée invalide : veuillez saisir un nombre (ex. 12.5).")


def demander_oui_non(message: str) -> bool:
    """
    Demande une confirmation oui/non.
    - Retourne True pour 'o'/'oui'/'y'
    - Retourne False pour 'n'/'non'
    - Redemande sinon.
    """
    while True:
        rep = input(message).strip().lower()
        if rep in ("o", "oui", "y"):
            return True
        if rep in ("n", "non"):
            return False
        print("Répondez par 'o' (oui) ou 'n' (non).")


# ---------------------------
# PROGRAMME PRINCIPAL
# ---------------------------

# Exercice 1 : Affichage de bienvenue
print("Bienvenue dans le mini-gestionnaire de dépenses !")

# Exercice 2 : Saisie du nom et message personnalisé
nom = input("Quel est votre nom ? ").strip()
if nom == "":  # si l’utilisateur presse juste Entrée, on met un nom par défaut
    nom = "Utilisateur"
print(f"Heureux de vous voir, {nom} 👋")

# Exercice 3 : Saisie du budget total (CHF)
budget = demander_float_positif("Entrez votre budget total (CHF) : ")

# Exercice 4 : Saisie du prix du premier article (>= 0)
article1 = demander_float_positif("Prix du premier article (CHF) : ")

# Exercice 5 : Saisie du prix du deuxième article (>= 0)
article2 = demander_float_positif("Prix du deuxième article (CHF) : ")

# Exercice 6 : Calcul du total des deux premiers articles
total2 = article1 + article2
print(f"Total des deux articles : {total2:.2f} CHF")

# Exercice 7 : Saisie du prix du troisième article (>= 0)
article3 = demander_float_positif("Prix du troisième article (CHF) : ")

# Exercice 8 : Calcul du total des trois articles
total3 = total2 + article3
print(f"Total des trois articles : {total3:.2f} CHF")

# Exercice 9 : Comparaison du total avec le budget
# Différence demandée = Budget - Total ; signe informatif :
#  - positif : il reste du budget
#  - négatif : on dépasse le budget
difference = budget - total3
print(f"Différence (Budget - Total) : {difference:.2f} CHF")
if difference >= 0:
    print(f"Il vous reste {difference:.2f} CHF dans votre budget.")
else:
    print(f"Vous dépassez le budget de {-difference:.2f} CHF.")

# Exercice 10 : Saisie et application d’une réduction (montant)
if demander_oui_non("Avez-vous une réduction à appliquer ? (o/n) : "):
    reduction = demander_float_positif("Montant de la réduction (CHF) : ")
    # Sécurité : on évite que le total devienne négatif
    if reduction > total3:
        print("La réduction dépasse le total : elle est plafonnée au total des articles.")
        reduction = total3
    total_apres_reduc = total3 - reduction
    print(f"Nouveau total après réduction : {total_apres_reduc:.2f} CHF")
else:
    print("Aucune réduction appliquée. Fin des exercices ✅")
