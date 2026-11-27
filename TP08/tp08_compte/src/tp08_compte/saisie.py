
"""Fonctions de saisie au clavier."""


def saisir_montant(message: str) -> int:
    """Demande un montant entier et recommence si la saisie est incorrecte.

    Le signe du montant est vérifié par les fonctions du module operations.
    """
    while True:
        saisie = input(message).strip()

        try:
            return int(saisie)
        except ValueError:
            print(
                f"« {saisie} » n'est pas un entier. "
                "Veuillez recommencer."
            )
