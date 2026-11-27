
"""TP05 : Gestion du stock d'une boutique."""

# TYPE ET CONSTANTES

type Article = tuple[str, int, int]

SEUIL_COMMANDE = 5
LARGEUR = 75


# PARTIE A : DONNÉES ET AFFICHAGE

def creer_stock_initial() -> list[Article]:
    """Crée et renvoie le stock initial de la boutique."""
    return [
        ("Riz", 25000, 12),
        ("Sucre", 10000, 3),
        ("Huile", 15000, 8),
        ("Lait", 5000, 2),
        ("Savon", 1000, 20),
        ("Farine", 7500, 10),
        ("Thé", 2500, 6),
    ]


def afficher_stock(stock: list[Article]) -> None:
    """Affiche les articles du stock dans des colonnes alignées."""
    print()
    print("=" * LARGEUR)
    print("                 ÉTAT DU STOCK")
    print("=" * LARGEUR)

    print(
        f"{'N°':<5}{'Article':<20}"
        f"{'Prix unitaire':>17}"
        f"{'Quantité':>12}"
        f"{'Valeur':>18}"
    )

    print("-" * LARGEUR)

    for numero, (nom, prix, quantite) in enumerate(stock, start=1):
        valeur = prix * quantite

        print(
            f"{numero:<5}{nom:<20}"
            f"{prix:>17,}"
            f"{quantite:>12}"
            f"{valeur:>18,}"
        )

    print("-" * LARGEUR)
    print(f"Valeur totale du stock : {valeur_totale(stock):,} FCFA")


# PARTIE B : FONCTIONS DE CALCUL

def valeur_totale(stock: list[Article]) -> int:
    """Calcule la valeur totale de tous les articles du stock."""
    total = 0

    for nom, prix, quantite in stock:
        total += prix * quantite

    return total


def articles_a_commander(
    stock: list[Article],
    seuil: int
) -> list[str]:
    """Renvoie les noms des articles dont la quantité est sous le seuil."""
    return [
        nom
        for nom, prix, quantite in stock
        if quantite < seuil
    ]


def trier_par_valeur(stock: list[Article]) -> list[Article]:
    """Renvoie une nouvelle liste triée par valeur décroissante."""
    return sorted(
        stock,
        key=lambda article: article[1] * article[2],
        reverse=True
    )


def chercher(stock: list[Article], nom: str) -> int | None:
    """Recherche un article sans tenir compte des majuscules."""
    for position, article in enumerate(stock):
        if article[0].casefold() == nom.casefold():
            return position

    return None


# PARTIE C : MODIFICATIONS DU STOCK

def ajouter_article(stock: list[Article], article: Article) -> None:
    """Ajoute un article si aucun article du même nom n'existe déjà."""
    if chercher(stock, article[0]) is None:
        stock.append(article)
        print("Article ajouté avec succès.")
    else:
        print("Cet article existe déjà dans le stock.")


def vendre(stock: list[Article], nom: str, quantite: int) -> bool:
    """Diminue la quantité en stock ; modifie la liste reçue directement."""
    position = chercher(stock, nom)

    if position is None or quantite <= 0:
        return False

    nom_article, prix, stock_disponible = stock[position]

    if stock_disponible < quantite:
        return False

    # Le tuple est immuable : on le remplace par un nouveau tuple.
    stock[position] = (
        nom_article,
        prix,
        stock_disponible - quantite
    )

    return True


# FONCTIONS DE SAISIE

def saisir_entier(message: str) -> int:
    """Demande un entier valide à l'utilisateur."""
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Erreur : veuillez saisir un nombre entier.")


# PARTIE D : PROGRAMME PRINCIPAL

def main() -> None:
    """Gère le stock et affiche le menu principal."""
    stock = creer_stock_initial()

    while True:
        print()
        print("=" * 45)
        print("          GESTION DU STOCK")
        print("=" * 45)

        print("1. Afficher le stock")
        print("2. Afficher le stock trié par valeur")
        print("3. Lister les articles à commander")
        print("4. Enregistrer une vente")
        print("5. Ajouter un article")
        print("0. Quitter")

        choix = input("Votre choix : ").strip()

        match choix:

            case "1":
                afficher_stock(stock)

            case "2":
                stock_trie = trier_par_valeur(stock)
                afficher_stock(stock_trie)

            case "3":
                articles = articles_a_commander(
                    stock,
                    SEUIL_COMMANDE
                )

                print()
                print("ARTICLES À COMMANDER")

                if articles:
                    for article in articles:
                        print(f"- {article}")
                else:
                    print("Aucun article à commander.")

            case "4":
                nom = input("Nom de l'article à vendre : ").strip()
                quantite = saisir_entier("Quantité à vendre : ")

                if vendre(stock, nom, quantite):
                    print("Vente enregistrée avec succès.")
                else:
                    print(
                        "Vente impossible : article inconnu "
                        "ou quantité insuffisante."
                    )

            case "5":
                nom = input("Nom du nouvel article : ").strip()

                prix = saisir_entier("Prix unitaire : ")
                quantite = saisir_entier("Quantité : ")

                if nom == "" or prix <= 0 or quantite <= 0:
                    print("Informations invalides.")
                else:
                    article: Article = (nom, prix, quantite)
                    ajouter_article(stock, article)

            case "0":
                print("Fin du programme. Merci !")
                break

            case _:
                print("Choix invalide. Tapez un nombre de 0 à 5.")


# LANCEMENT DU PROGRAMME

if __name__ == "__main__":
    main()
