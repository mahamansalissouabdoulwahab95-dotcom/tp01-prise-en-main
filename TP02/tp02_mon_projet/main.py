# Ticket de caisse — TP02

NOM_BOUTIQUE = "ALIMENTATION AL BARAKA"
TAUX_REMISE = 0.05

print("=" * 36)
print(NOM_BOUTIQUE)
print("=" * 36)

client = input("Nom du client : ").strip().title()
article = input("Nom de l'article : ").strip().upper()
prix_unitaire = int(input("Prix unitaire en FCFA : "))
quantite = int(input("Quantité achetée : "))

montant_brut = prix_unitaire * quantite

# int() transforme le montant de remise en entier de FCFA.
# On utilise int() pour ne conserver que les francs entiers (sans décimales).
montant_remise = int(montant_brut * TAUX_REMISE)
net_a_payer = montant_brut - montant_remise

# Le séparateur :, permet d'afficher les milliers avec une virgule.
# On le remplace par une espace pour respecter la présentation demandée.
def fcfa(montant):
    return f"{montant:,}".replace(",", " ") + " FCFA"

print()
print(f"Client : {client}")
print("-" * 36)
print(f"{'Article':<18}: {article}")
print(f"{'Prix unitaire':<18}: {fcfa(prix_unitaire)}")
print(f"{'Quantité':<18}: {quantite}")
print(f"{'Montant brut':<18}: {fcfa(montant_brut)}")
print(f"{f'Remise ({TAUX_REMISE:.0%})':<18}: {fcfa(montant_remise)}")
print("-" * 36)
print(f"{'NET À PAYER':<18}: {fcfa(net_a_payer)}")
print("=" * 36)
print("Jazakoumoullahou Khayran !")
