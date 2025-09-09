# ==============================================================
#  Auteur        : Marc Schilter
#  Date création : 02.09.2025
#  Dernière modif: 02.09.2025
#  Présentation  : Petit quiz de révision des tables de multiplication.
#                  Le programme pose 10 questions en tirant au hasard
#                  deux entiers (1..10). L’utilisateur saisit le produit.
#                  Barème : +1 par bonne réponse, -1 sinon. Affiche
#                  le score final et le nombre de bonnes réponses.
#  Encodage      : UTF-8
#  Version       : 1.0
# ==============================================================

import random

# ---------------------------
# FONCTIONS D'ENTRÉE/VALIDATION
# ---------------------------

def demander_entier(prompt: str) -> int:
    """
    Demande un ENTIER (positif ou négatif) à l’utilisateur et répète la
    question jusqu’à obtenir une saisie valide.
    - Utilise int() dans un bloc try/except pour capturer les erreurs.
    - strip() supprime les espaces parasites.
    """
    while True:
        texte = input(prompt).strip()
        try:
            return int(texte)
        except ValueError:
            print("Entrée invalide : veuillez saisir un ENTIER (ex. 42).")


# ---------------------------
# FONCTION QUI POSE UNE QUESTION
# ---------------------------

def poser_question(min_val: int = 1, max_val: int = 10) -> int:
    """
    Tire deux entiers a et b uniformément dans [min_val, max_val] (bornes incluses),
    affiche la question, lit la réponse de l’utilisateur et renvoie le score
    de la question : +1 si correct, -1 sinon.
    - random.randint(x, y) est inclusif : x ≤ N ≤ y.
    - Feedback immédiat : on indique la bonne réponse si l’utilisateur se trompe.
    """
    a = random.randint(min_val, max_val)
    b = random.randint(min_val, max_val)
    produit_attendu = a * b

    reponse = demander_entier(f"Combien font {a} × {b} ? ")
    if reponse == produit_attendu:
        print("✅ Correct ! +1 point\n")
        return +1
    else:
        print(f"❌ Incorrect. La bonne réponse était {produit_attendu}. -1 point\n")
        return -1


# ---------------------------
# PROGRAMME PRINCIPAL
# ---------------------------

def main() -> None:
    """
    Orchestration du quiz :
    - 10 itérations (questions),
    - cumul du score (+1 / -1),
    - comptage des réponses correctes,
    - affichage du résultat final.
    """
    nb_questions = 10
    score = 0
    bonnes_reponses = 0

    print("=== Révision des tables de multiplication (1 à 10) ===")
    print(f"Barème : +1 par bonne réponse, -1 sinon. {nb_questions} questions.\n")

    for i in range(1, nb_questions + 1):
        print(f"Question {i}/{nb_questions}")
        points = poser_question(1, 10)
        score += points
        if points > 0:
            bonnes_reponses += 1

    print("=== Résultats ===")
    print(f"Bonnes réponses : {bonnes_reponses}/{nb_questions}")
    print(f"Score final     : {score} point(s)")

if __name__ == "__main__":
    main()
