# ==============================================================
#  Auteur        : Marc Schilter
#  Date création : 02.09.2025
#  Dernière modif : 02.09.2025
#  Présentation : Série d'exercices guidés sur la gestion de dépenses
#                  en console, pour pratiquer les tests booléens.
#                  Le programme :
#                    1) affiche un message de bienvenue,
#                    2) saisit le nom de l’utilisateur,
#                    3) saisit un budget total (CHF),
#                    4) saisit les prix de 3 articles,
#                    5) vérifie après 1, 2 puis 3 achats si le budget
#                       est dépassé (tests booléens), calcule le total
#                       et le budget restant,
#                    6) propose d’appliquer une réduction (CHF) et
#                       affiche le nouveau total.
#                  Les saisies acceptent la virgule comme séparateur
#                  décimal et sont validées pour éviter les valeurs négatives.
#  Encodage : UTF-8
#  Version       : 1.0
# ==============================================================

# ---------------------------
# FONCTIONS D'ENTRÉE/SÉCURISATION
# ---------------------------

def demander_float_positif(message: str) -> float | None:
    """
    Demande un nombre réel >= 0 et répète la question tant que la saisie est invalide.
    - On utilise .replace(",", ".") pour tolérer les virgules comme séparateur décimal.
    - Test booléen clé : x < 0 (vrai/faux) pour rejeter les valeurs négatives.
    """
    while True:
        texte = input(message).strip().replace(",", ".")
        try:
            x = float(texte)
            if x < 0:  # test booléen : True si x est négatif -> on refuse
                print("Erreur : la valeur ne peut pas être négative. Réessayez.")
                continue
            return x
        except ValueError:
            print("Entrée invalide : veuillez saisir un nombre (ex : 12.5).")


def demander_oui_non(message: str) -> bool:
    """
    Pose une question fermée et renvoie un booléen.
    - True  pour 'o', 'oui', 'y'
    - False pour 'n', 'non'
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
print("Bienvenue dans le gestionnaire de dépenses !")

# Exercice 2 : Saisie du nom et message personnalisé
nom = input("Quel est votre nom ? ").strip()
if nom == "":  # test booléen simple pour une saisie vide
    nom = "Utilisateur"
print(f"Heureux de vous voir, {nom} 👋")

# Exercice 3 : Saisie du budget total
budget = demander_float_positif("Entrez votre budget total (CHF) : ")

# Exercice 4 : Saisie du prix du premier article
article1 = demander_float_positif("Prix du premier article (CHF) : ")

# Exercice 5 : Vérification du budget après le premier achat
# On crée un booléen explicite pour montrer la logique (True si dépasse le budget)
depasse_apres1 = article1 > budget
if depasse_apres1:
    print("⚠️  Le prix du premier article dépasse votre budget.")
else:
    reste_apres1 = budget - article1
    print(f"Après le premier achat, il vous reste {reste_apres1:.2f} CHF.")

# Exercice 6 : Saisie du prix du deuxième article
article2 = demander_float_positif("Prix du deuxième article (CHF) : ")

# Exercice 7 : Total des deux articles et vérification du budget
total2 = article1 + article2
depasse_apres2 = total2 > budget  # test booléen : True si total2 dépasse le budget
if depasse_apres2:
    depasse_de2 = total2 - budget
    print(f"⚠️  Le total des deux articles ({total2:.2f} CHF) dépasse le budget de {depasse_de2:.2f} CHF.")
else:
    reste_apres2 = budget - total2
    print(f"Total des deux articles : {total2:.2f} CHF. Budget restant : {reste_apres2:.2f} CHF.")

# Exercice 8 : Saisie du prix du troisième article
article3 = demander_float_positif("Prix du troisième article (CHF) : ")

# Exercice 9 : Total des trois articles et vérification du budget
total3 = article1 + article2 + article3
depasse_apres3 = total3 > budget  # booléen final pour 3 articles
if depasse_apres3:
    depasse_de3 = total3 - budget
    print(f"⚠️  Le total des trois articles ({total3:.2f} CHF) dépasse le budget de {depasse_de3:.2f} CHF.")
else:
    reste_apres3 = budget - total3
    print(f"Total des trois articles : {total3:.2f} CHF. Budget restant : {reste_apres3:.2f} CHF.")

# Exercice 10 : Saisie et application d’une réduction (en CHF, montant absolu)
a_reduc = demander_oui_non("Disposez-vous d’une réduction (montant en CHF) ? (o/n) : ")
if a_reduc:
    reduc = demander_float_positif("Entrez le montant de la réduction (CHF) : ")

    # Sécurité : on évite un total négatif en plafonnant la réduction au total courant
    if reduc > total3:  # test booléen : True si la réduction dépasse le total
        print("ℹ️  La réduction dépasse le total : elle est plafonnée au total des articles.")
        reduc = total3

    total_apres_reduc = total3 - reduc
    # Nouveau test du budget après réduction
    depasse_apres_reduc = total_apres_reduc > budget
    if depasse_apres_reduc:
        depasse_de = total_apres_reduc - budget
        print(f"Après réduction, nouveau total : {total_apres_reduc:.2f} CHF (toujours {depasse_de:.2f} CHF au-dessus du budget).")
    else:
        reste_apres_reduc = budget - total_apres_reduc
        print(f"Après réduction, nouveau total : {total_apres_reduc:.2f} CHF. Nouveau budget restant : {reste_apres_reduc:.2f} CHF.")
else:
    print("Aucune réduction appliquée. Calcul terminé ✅")
