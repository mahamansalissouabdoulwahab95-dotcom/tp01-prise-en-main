
# ==========================================
# TP03 - GESTION D'UNE CAISSE
# ==========================================

# CONSTANTES
NOM_BOUTIQUE = "ALIMENTATION AL BARAKA"

SEUIL_REMISE_5 = 20000
SEUIL_REMISE_10 = 50000

TAUX_REMISE_5 = 0.05
TAUX_REMISE_10 = 0.10

TAUX_FRAIS_MOBILE = 0.01


# ==========================================
# PARTIE A : SAISIE DES ARTICLES
# ==========================================

montant_total = 0
nombre_articles = 0

print("=" * 50)
print(f"{NOM_BOUTIQUE:^50}")
print("=" * 50)

while True:

    nom_article = input("\nNom de l'article (Entrée pour terminer) : ").strip().upper()

    # Arrêt si le nom est vide
    if nom_article == "":
        break

    prix_unitaire = int(input("Prix unitaire en FCFA : "))
    quantite = int(input("Quantité : "))

    # Vérification du prix et de la quantité
    if prix_unitaire <= 0 or quantite <= 0:
        print("Erreur : prix et quantité doivent être positifs.")
        continue

    # Calcul du montant de l'article
    montant = prix_unitaire * quantite

    # Mise à jour du total et du nombre d'articles
    montant_total += montant
    nombre_articles += 1

    # Affichage de la ligne de l'article
    print("-" * 50)
    print(f"{'Article':<16} {'Quantité':>8} {'Prix':>10} {'Montant':>12}")
    print(f"{nom_article:<16} {quantite:>8} {prix_unitaire:>10} {montant:>12}")


# ==========================================
# PARTIE B : CALCUL DE LA REMISE
# ==========================================

# Si aucun article n'a été accepté, on arrête le traitement.
if nombre_articles == 0:

    print("\nAucun article enregistré.")
    print("Aucun achat effectué.")

else:

    if montant_total >= SEUIL_REMISE_10:
        taux_remise = TAUX_REMISE_10

    elif montant_total >= SEUIL_REMISE_5:
        taux_remise = TAUX_REMISE_5

    else:
        taux_remise = 0

    # La remise est arrondie au franc CFA le plus proche.
    montant_remise = round(montant_total * taux_remise)

    montant_apres_remise = montant_total - montant_remise


    # ==========================================
    # PARTIE C : MODE DE PAIEMENT
    # ==========================================

    while True:
        mode_paiement = input(
            "\nMode de paiement (E = Espèces, M = Mobile, C = Crédit) : "
        ).strip().upper()

        if mode_paiement in ("E", "M", "C"):
            break

        print("Choix invalide. Veuillez saisir E, M ou C.")

    frais = 0

    match mode_paiement:

        case "E":
            print("\nPaiement en espèces.")

        case "M":
            frais = round(montant_apres_remise * TAUX_FRAIS_MOBILE)
            print("\nPaiement mobile.")

        case "C":
            print("\nLe montant est inscrit au cahier du client.")

    # Calcul du net à payer
    net_a_payer = montant_apres_remise + frais


    # ==========================================
    # PARTIE C : RECAPITULATIF
    # ==========================================

    print("\n" + "=" * 50)
    print(f"{'RECAPITULATIF DE LA VENTE':^50}")
    print("=" * 50)

    print(f"{'Nombre d articles':<30}: {nombre_articles}")
    print(f"{'Montant brut':<30}: {montant_total:,} FCFA".replace(",", " "))
    print(f"{'Remise':<30}: {montant_remise:,} FCFA".replace(",", " "))
    print(f"{'Frais de paiement':<30}: {frais:,} FCFA".replace(",", " "))
    print("-" * 50)
    print(f"{'NET A PAYER':<30}: {net_a_payer:,} FCFA".replace(",", " "))
    print("=" * 50)

    print("Merci pour votre visite !")
