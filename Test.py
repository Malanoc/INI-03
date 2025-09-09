# ==============================================================
#  Auteur        : Marc Schilter
#  Date création : 09.09.2025
#  Dernière modif : 09.09.2025
#  Présentation : Application console qui calcule l’« âge humain »
#                  d’un animal de compagnie selon le choix de
#                  l’utilisateur (chien, chat, perroquet, tortue de mer).
#                  L’utilisateur choisit l’animal par un numéro, saisit
#                  l’âge réel (nombre possiblement non entier). Le
#                  programme applique la règle de conversion, affiche
#                  l’âge réel et, si non nul, l’âge humain. La boucle4
#                  recommence tant que le choix correspond à un animal ;
#                  sinon, un message « n’existe pas » est affiché et on
#                  quitte.
#  Encodage : UTF-8
#  Version       : 1.0
# ==============================================================

# ---------------------------
# FONCTIONS D’ENTRÉE/VALIDATION
# ---------------------------


#  Affiche le menu et demande un numéro de 1 à 4.
#     - Retourne l’entier saisi si c’est 1 à 4.
#     - Retourne tout autre entier si l’utilisateur sort des bornes (ce sera géré comme « n’existe pas »).
#     - Si la saisie n’est pas un entier, on la traite comme invalide (« n’existe pas »).
#  Saisie non entière → renvoyée comme invalide (hors 1 à 4)
def demander_choix_animal() -> int:
    print("Choisissez un animal :")
    print("  1. Chien")
    print("  2. Chat")
    print("  3. Perroquet")
    print("  4. Tortue de mer")
    choix_txt = input("Votre choix (1-4) : ").strip()

    return int(choix_txt)

# Demande un âge réel (float >= 0). Accepte la virgule comme séparateur décimal.
#     Boucle tant que l’entrée est invalide.
def demander_age_reel(message: str) -> float | None:

        txt = input(message).strip().replace(",", ".")
        try:
            age = float(txt)
            if age < 0:
                print("Erreur : l’âge ne peut pas être négatif. Réessayez.")
            return age
        except ValueError:
            print("Entrée invalide : veuillez saisir un nombre (ex. 3.5).")




# ---------------------------
# LOGIQUE DE CONVERSION
# ---------------------------

# Calcule l’âge humain en fonction de l’animal choisi.
#      1 : chien → ×7
#      2 : chat → ×5
#      3 : perroquet → ×2
#      4 : tortue de mer→ ÷2
#    Si l’animal n’existe pas (id hors 1 à 4), on renvoie 0.
def age_humain(animal_id: int, age_reel: float) -> float:
    if animal_id == 1:      # chien
        return age_reel * 7
    elif animal_id == 2:    # chat
        return age_reel * 5
    elif animal_id == 3:    # perroquet
        return age_reel * 2
    elif animal_id == 4:    # tortue de mer
        return age_reel / 2
    else:
        return 0.0

# Retourne le nom lisible de l’animal pour l’affichage.
def nom_animal(animal_id: int) -> str:
    return {
        1: "chien",
        2: "chat",
        3: "perroquet",
        4: "tortue de mer",
    }.get(animal_id)


# ---------------------------
# PROGRAMME PRINCIPAL
# ---------------------------

# Boucle principale :
#      - Affiche le menu de choix d'animal et lit le numéro choisi.
#      - Si le numéro {1,2,3,4} : demande l’âge réel (float), calcule l’âge humain.
#        * Affiche systématiquement l’âge réel (1 décimale).
#        * Affiche l’âge humain (1 décimale) uniquement s’il n'est pas égal à 0 ET si le choix est valable.
#        * Puis réaffiche le menu.
#      - Sinon : affiche « L’animal n’existe pas » et termine.
def main() -> None:

    while True:
        choix = demander_choix_animal()
        if choix not in (1, 2, 3, 4):
            print("L’animal n’existe pas. Fin du programme.")
            break

        # Saisie de l’âge réel (en float).
        age_reel = demander_age_reel(f"Entrez l’âge réel du {nom_animal(choix)} : ")

        # Calcul de l’âge humain selon la règle associée à l’animal.
        age_eq = age_humain(choix, age_reel)

        # Affichage (1 chiffre après la virgule)
        print(f"Âge réel du {nom_animal(choix)} : {age_reel:.1f} an(s)")
        # Afficher l’âge humain uniquement s’il est différent de 0 ET que le choix était valide.
        if age_eq != 0:
            print(f"Âge humain estimé : {age_eq:.1f} an(s)")

        # La boucle continue automatiquement. On repropose le menu tant qu’un choix 1 à 4 est saisi.

if __name__ == "__main__":
    main()
