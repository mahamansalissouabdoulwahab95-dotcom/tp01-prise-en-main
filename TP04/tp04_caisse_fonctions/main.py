
# TP04 : Gestion de caisse avec fonctions
# Université Islamique du Niger
# Année universitaire 2026-2027

# CONSTANTES
SEUIL_REMISE_5 = 20000
SEUIL_REMISE_10 = 50000

TAUX_REMISE_5 = 0.05
TAUX_REMISE_10 = 0.10

TAUX_FRAIS_MOBILE = 0.01

LARGEUR = 65


# PARTIE A : FONCTIONS DE CALCUL

def calculer_taux_remise(montant: int) -> float:
    """Renvoie le taux de remise selon le montant total."""
    if montant >= SEUIL_REMISE_10:
        return TAUX_REMISE_10
    elif montant >= SEUIL_REMISE_5:
        return TAUX_REMISE_5
    return 0.0


def calculer_remise(montant: int) -> int:
    """Calcule et renvoie le montant de la remise en FCFA."""
    taux = calculer_taux_remise(montant)
    return round(montant * taux)


def calculer_frais(net: int, mode: str) -> int:
    """Calcule les frais supplémentaires selon le mode de paiement."""
    if mode == "M":
        return round(net * TAUX_FRAIS_MOBILE)
    return 0


def formater_montant(montant: int) -> str:
    """Formate un montant avec des espaces et FCFA."""
    return f"{montant:,}".replace(",", " ") + " FCFA"


# PARTIE B : FONCTIONS DE SAISIE ET D'AFFICHAGE

def saisir_entier_positif(message: str) -> int:
    """Demande un entier strictement positif."""
    while True:
        try:
            valeur = int(input(message))
            if valeur > 0:
                return valeur
            print("Erreur : veuillez saisir un entier positif.")
        except ValueError:
            print("Erreur : veuillez saisir un nombre entier.")


def saisir_mode_paiement() -> str:
    """Demande et renvoie un mode de paiement valide."""
    while True:
        mode = input(
            "Mode de paiement (E = Espèces, M = Mobile, C = Crédit) : "
        ).strip().upper()

        match mode:
            case "E" | "M" | "C":
                return mode
            case _:
                print("Choix invalide. Tapez E, M ou C.")


def afficher_ligne(
    article: str,
    quantite: int,
    prix_unitaire: int
) -> None:
    """Affiche une ligne d'article alignée sur le ticket."""
    montant = quantite * prix_unitaire

    print(
        f"{article:<20}"
        f"{quantite:>10}"
        f"{formater_montant(prix_unitaire):>18}"
        f"{formater_montant(montant):>20}"
    )


def afficher_recapitulatif(
    nombre_articles: int,
    montant_total: int,
    remise: int,
    frais: int,
    net_a_payer: int
) -> None:
    """Affiche le récapitulatif final de la caisse."""
    print()
    print("=" * LARGEUR)
    print("              RÉCAPITULATIF DE LA CAISSE")
    print("=" * LARGEUR)

    print(f"Nombre d'articles : {nombre_articles}")
    print(f"Montant brut      : {formater_montant(montant_total)}")
    print(f"Remise            : {formater_montant(remise)}")
    print(f"Frais éventuels   : {formater_montant(frais)}")

    print("-" * LARGEUR)

    print(f"NET À PAYER       : {formater_montant(net_a_payer)}")

    print("=" * LARGEUR)


# PARTIE C : PROGRAMME PRINCIPAL

def main() -> None:
    """Gère la saisie des articles et le paiement du client."""

    montant_total = 0
    nombre_articles = 0

    print("=" * LARGEUR)
    print("                 GESTION DE LA CAISSE")
    print("=" * LARGEUR)

    print(
        f"{'Article':<20}"
        f"{'Quantité':>10}"
        f"{'Prix unitaire':>18}"
        f"{'Montant':>20}"
    )

    # Saisie des articles
    while True:

        print()
        nom = input(
            "Nom de l'article (Entrée pour terminer) : "
        ).strip()

        if nom == "":
            break

        prix = saisir_entier_positif("Prix unitaire en FCFA : ")
        quantite = saisir_entier_positif("Quantité : ")

        afficher_ligne(nom, quantite, prix)

        montant = prix * quantite
        montant_total += montant
        nombre_articles += 1

    # Calcul de la remise
    remise = calculer_remise(montant_total)

    montant_net = montant_total - remise

    # Choix du paiement
    print()
    mode = saisir_mode_paiement()

    match mode:
        case "E":
            print("Paiement en espèces.")
        case "M":
            print("Paiement mobile.")
        case "C":
            print("Montant inscrit au cahier du client.")

    # Calcul des frais
    frais = calculer_frais(montant_net, mode)

    net_a_payer = montant_net + frais

    # Affichage du récapitulatif
    afficher_recapitulatif(
        nombre_articles,
        montant_total,
        remise,
        frais,
        net_a_payer
    )


# LANCEMENT DU PROGRAMME

if __name__ == "__main__":
    main()
