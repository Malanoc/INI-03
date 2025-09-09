# ==============================================================
#  Auteur        : Marc Schilter
#  Date création : 19.08.2025
#  Dernière modif: 02.09.2025
#  Présentation  : Ce programme demande l’année de naissance de l’utilisateur, calcule son âge actuel, puis
#                  affiche l’équivalent en années, mois, semaines, jours, heures, minutes et secondes.
#  Encodage      : UTF-8
#  Version       : 1.0
# ==============================================================


# On importe datetime pour récupérer l'année actuelle automatiquement
from datetime import datetime

# 1. Demander l'année de naissance à l'utilisateur
annee_naissance = int(input("Entrez votre année de naissance : "))

# 2. Récupérer l'année actuelle
annee_actuelle = datetime.now().year

# 3. Calcul de l'âge en années
age_annees = annee_actuelle - annee_naissance

# 4. Conversions
age_mois = age_annees * 12
age_semaines = age_annees * 52   # approximation (ne tient pas compte des jours en plus)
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
