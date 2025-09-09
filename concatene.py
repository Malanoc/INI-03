def concat_deux_premiers(a: str, b: str) -> str:
    return a[:2] + "-" + b[:2]

# Exemple d'utilisation
s1 = "PK37-CPNV-1005"
s2 = "1006GareSmith"

resultat = concat_deux_premiers(s1, s2)
print(resultat)  # Affiche : PK-10
