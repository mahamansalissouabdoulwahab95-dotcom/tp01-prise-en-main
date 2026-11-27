
"""Programme principal du compte de paiement mobile."""

from tp08_compte.erreurs import CompteError
from tp08_compte.operations import deposer, retirer, transferer
from tp08_compte.saisie import saisir_montant


def main() -> None:
    """Affiche le menu et gère les opérations du compte."""
    compte = {
        "titulaire": "Abdoul",
        "solde": 100_000,
    }

    historique: list[str] = []

    print("=" * 45)
    print("       COMPTE DE PAIEMENT MOBILE")
    print("=" * 45)
    print(f"Titulaire : {compte['titulaire']}")

    while True:
        print("\n----------- MENU PRINCIPAL -----------")
        print("1. Consulter le solde")
        print("2. Déposer de l'argent")
        print("3. Retirer de l'argent")
        print("4. Transférer de l'argent")
        print("0. Quitter")
        print("--------------------------------------")

        try:
            choix = input("Votre choix : ").strip()

            if choix == "1":
                print(f"Solde actuel : {compte['solde']} FCFA")

            elif choix == "2":
                montant = saisir_montant("Montant à déposer : ")
                nouveau_solde = deposer(compte["solde"], montant)
                compte["solde"] = nouveau_solde

                historique.append(
                    f"Dépôt de {montant} FCFA"
                )
                print("Dépôt effectué avec succès.")

            elif choix == "3":
                montant = saisir_montant("Montant à retirer : ")
                ancien_solde = compte["solde"]
                nouveau_solde = retirer(ancien_solde, montant)
                compte["solde"] = nouveau_solde

                frais = (montant + 99) // 100
                historique.append(
                    f"Retrait de {montant} FCFA "
                    f"(frais : {frais} FCFA)"
                )
                print("Retrait effectué avec succès.")

            elif choix == "4":
                numero = input(
                    "Numéro du destinataire (8 chiffres) : "
                ).strip()
                montant = saisir_montant("Montant à transférer : ")

                ancien_solde = compte["solde"]
                nouveau_solde = transferer(
                    ancien_solde, montant, numero
                )
                compte["solde"] = nouveau_solde

                frais = (montant + 99) // 100
                historique.append(
                    f"Transfert de {montant} FCFA vers {numero} "
                    f"(frais : {frais} FCFA)"
                )
                print("Transfert effectué avec succès.")

            elif choix == "0":
                print("\nMerci d'avoir utilisé notre service.")
                break

            else:
                print("Choix invalide. Veuillez choisir de 0 à 4.")

        except CompteError as erreur:
            print(f"\nOpération refusée : {erreur}")

        except KeyboardInterrupt:
            print("\n\nProgramme interrompu au clavier.")
            break

    print("\n========== HISTORIQUE DES OPÉRATIONS ==========")

    if historique:
        for numero, operation in enumerate(historique, start=1):
            print(f"{numero}. {operation}")
    else:
        print("Aucune opération effectuée.")

    print(f"\nSolde final : {compte['solde']} FCFA")
    print("Au revoir !")


if __name__ == "__main__":
    main()
