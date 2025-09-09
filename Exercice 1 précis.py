# ==============================================================
#  Auteur        : Marc Schilter
#  Date création : 19.08.2025
#  Dernière modif: 02.09.2025
#  Présentation  : Ce programme demande l’année de naissance de  l’utilisateur, calcule son âge actuel, puis
#                  affiche l’équivalent en années, mois, semaines, jours, heures, minutes et secondes.
#                  Il prend en compte la date exacte de naissance.
#  Encodage      : UTF-8
#  Version       : 1.0
# ==============================================================

from datetime import datetime

# 1. Demander la date de naissance complète à l'utilisateur
jour = int(input("Entrez votre jour de naissance (1-31) : "))
mois = int(input("Entrez votre mois de naissance (1-12) : "))
annee_naissance = int(input("Entrez votre année de naissance : "))

# 2. Récupérer la date actuelle
aujourdhui = datetime.now()

# 3. Calcul de l'âge en années
age_annees = aujourdhui.year - annee_naissance

# Vérifier si l'anniversaire est déjà passé cette année
if (aujourdhui.month, aujourdhui.day) < (mois, jour):
    age_annees -= 1   # On enlève 1 si l'anniversaire n'est pas encore arrivé

# 4. Conversions (approximatives pour mois, semaines, jours, etc.)
age_mois = age_annees * 12
age_semaines = age_annees * 52
age_jours = age_semaines * 7
age_heures = age_jours * 24
age_minutes = age_heures * 60
age_secondes = age_minutes * 60

# 5. Affichage
print(f"Vous avez environ :")
print(f"- {age_annees} années")
print(f"- {age_mois} mois")
print(f"- {age_semaines} semaines")
print(f"- {age_jours} jours")
print(f"- {age_heures} heures")
print(f"- {age_minutes} minutes")
print(f"- {age_secondes} secondes")