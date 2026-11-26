

# ==============================
# CONSTANTES
# ==============================

NOM_BOUTIQUE = "ALIMENTATION AL BARAKA"
TAUX_REMISE = 0.05  # Remise de 5 %


# ==============================
# PARTIE A : SAISIE
# ==============================

nom_client = input("Entrez le nom du client : ").strip().title()
nom_article = input("Entrez le nom de l'article : ").strip().upper()

prix_unitaire = int(input("Entrez le prix unitaire en FCFA : "))
quantite = int(input("Entrez la quantité achetée : "))


# ==============================
# PARTIE B : CALCULS
# ==============================

montant_brut = prix_unitaire * quantite

# int() permet de convertir la remise en nombre entier de FCFA.
montant_remise = int(montant_brut * TAUX_REMISE)

net_a_payer = montant_brut - montant_remise


# ==============================
# PARTIE C : AFFICHAGE DU TICKET
# ==============================

print("=" * 36)
print(f"{NOM_BOUTIQUE:^36}")
print("=" * 36)

print(f"{'Client :':<16}{nom_client}")

print("-" * 36)

print(f"{'Article':<16}: {nom_article}")
print(f"{'Prix unitaire':<16}: {prix_unitaire} FCFA")
print(f"{'Quantité':<16}: {quantite}")
print(f"{'Montant brut':<16}: {montant_brut} FCFA")
print(f"{'Remise (5 %)':<16}: {montant_remise} FCFA")

print("-" * 36)

print(f"{'NET À PAYER':<16}: {net_a_payer} FCFA")

print("=" * 36)
print("Jazakoumoullahou Khayran !")
