
"""TP06 — Analyse des ventes hebdomadaires d'une boutique."""

type Vente = tuple[str, str, str, int, int]

LARGEUR = 65


def creer_ventes() -> list[Vente]:
    """Renvoie la liste des ventes enregistrées pendant la semaine."""
    return [
        ("lundi", "Oumarou", "riz", 5, 600),
        ("lundi", "Mariama", "sucre", 2, 850),
        ("mardi", "Oumarou", "huile", 1, 1500),
        ("mardi", "Farida", "riz", 10, 600),
        ("mercredi", "Mariama", "riz", 3, 600),
        ("mercredi", "Oumarou", "sucre", 4, 850),
        ("jeudi", "Hamza", "lait", 6, 500),
        ("jeudi", "Farida", "huile", 2, 1500),
        ("vendredi", "Oumarou", "lait", 2, 500),
        ("vendredi", "Mariama", "huile", 1, 1500),
    ]


def chiffre_par_article(ventes: list[Vente]) -> dict[str, int]:
    """Calcule le chiffre d'affaires total réalisé pour chaque article."""
    chiffres: dict[str, int] = {}

    for jour, client, article, quantite, prix_unitaire in ventes:
        montant = quantite * prix_unitaire
        chiffres[article] = chiffres.get(article, 0) + montant

    return chiffres


def chiffre_par_client(ventes: list[Vente]) -> dict[str, int]:
    """Calcule le montant total dépensé par chaque client."""
    depenses: dict[str, int] = {}

    for jour, client, article, quantite, prix_unitaire in ventes:
        montant = quantite * prix_unitaire
        depenses[client] = depenses.get(client, 0) + montant

    return depenses


def articles_par_client(ventes: list[Vente]) -> dict[str, list[str]]:
    """Renvoie les articles achetés par chaque client, sans doublon et triés."""
    articles: dict[str, set[str]] = {}

    for jour, client, article, quantite, prix_unitaire in ventes:
        if client not in articles:
            articles[client] = set()
        articles[client].add(article)

    return {
        client: sorted(liste_articles)
        for client, liste_articles in articles.items()
    }


def clients_du_jour(ventes: list[Vente], jour: str) -> set[str]:
    """Renvoie l'ensemble des clients ayant effectué un achat ce jour-là."""
    return {
        client
        for date, client, article, quantite, prix_unitaire in ventes
        if date == jour
    }


def clients_fideles(ventes: list[Vente], jours: list[str]) -> set[str]:
    """Renvoie les clients présents chacun des jours indiqués."""
    if not jours:
        return set()

    fideles = clients_du_jour(ventes, jours[0])

    for jour in jours[1:]:
        fideles = fideles & clients_du_jour(ventes, jour)

    return fideles


def meilleur_client(ventes: list[Vente]) -> str:
    """Renvoie le nom du client qui a dépensé le plus."""
    depenses = chiffre_par_client(ventes)

    if not depenses:
        return ""

    return max(depenses, key=depenses.get)


def afficher_entete() -> None:
    """Affiche le titre du rapport des ventes."""
    print("=" * LARGEUR)
    print("       RAPPORT HEBDOMADAIRE DES VENTES")
    print("=" * LARGEUR)


def main() -> None:
    """Exécute les calculs et affiche le rapport hebdomadaire."""
    ventes = creer_ventes()

    # Compréhension : ventes dont le montant dépasse 3 000 FCFA.
    ventes_importantes = [
        vente for vente in ventes
        if vente[3] * vente[4] > 3000
    ]

    # Compréhension : ensemble des articles vendus.
    articles = {vente[2] for vente in ventes}

    # Compréhension : dictionnaire article et prix unitaire.
    prix_articles = {vente[2]: vente[4] for vente in ventes}

    chiffres = chiffre_par_article(ventes)
    depenses = chiffre_par_client(ventes)
    articles_clients = articles_par_client(ventes)
    gagnant = meilleur_client(ventes)
    fideles = clients_fideles(ventes, ["lundi", "mardi", "mercredi"])

    afficher_entete()

    print("\n1. CHIFFRE D'AFFAIRES PAR ARTICLE")
    print("-" * LARGEUR)
    for article, montant in sorted(
        chiffres.items(), key=lambda element: element[1], reverse=True
    ):
        print(f"{article:<20} {montant:>12,} FCFA")

    print("\n2. MEILLEUR CLIENT")
    print("-" * LARGEUR)
    print(f"Client : {gagnant}")
    print(f"Montant dépensé : {depenses.get(gagnant, 0):,} FCFA")

    print("\n3. ARTICLES ACHETÉS PAR CLIENT")
    print("-" * LARGEUR)
    for client, liste_articles in sorted(articles_clients.items()):
        print(f"{client:<15} : {', '.join(liste_articles)}")

    print("\n4. CLIENTS PRÉSENTS LUNDI, MARDI ET MERCREDI")
    print("-" * LARGEUR)
    if fideles:
        for client in sorted(fideles):
            print(client)
    else:
        print("Aucun client n'est venu ces trois jours.")

    print("\n5. VENTES DE PLUS DE 3 000 FCFA")
    print("-" * LARGEUR)
    for jour, client, article, quantite, prix in ventes_importantes:
        print(
            f"{jour:<10} {client:<12} {article:<10} "
            f"{quantite:>3} x {prix:>5} = {quantite * prix:>6,} FCFA"
        )

    print("\n6. ARTICLES ET PRIX UNITAIRES")
    print("-" * LARGEUR)
    for article in sorted(articles):
        print(f"{article:<15} : {prix_articles[article]:,} FCFA")

    print("\n" + "=" * LARGEUR)
    print("Fin du rapport.")
    print("=" * LARGEUR)


if __name__ == "__main__":
    main()
