
"""Opérations financières du compte de paiement mobile."""

from tp08_compte.erreurs import (
    MontantInvalideError,
    NumeroInvalideError,
    PlafondDepasseError,
    SoldeInsuffisantError,
)

PLAFOND_MAX = 2_000_000
TAUX_FRAIS = 0.01


def deposer(solde: int, montant: int) -> int:
    """Dépose un montant sur le compte.

    Lève :
        MontantInvalideError : si le montant est nul ou négatif.
        PlafondDepasseError : si le nouveau solde dépasse 2 000 000 FCFA.
    """
    if montant <= 0:
        raise MontantInvalideError(
            "Le montant du dépôt doit être supérieur à zéro."
        )

    nouveau_solde = solde + montant

    if nouveau_solde > PLAFOND_MAX:
        raise PlafondDepasseError(
            f"Opération refusée : le plafond est de {PLAFOND_MAX:,} FCFA."
        )

    return nouveau_solde


def retirer(solde: int, montant: int) -> int:
    """Retire un montant avec des frais de 1 %.

    Lève :
        MontantInvalideError : si le montant est nul ou négatif.
        SoldeInsuffisantError : si le solde ne couvre pas le retrait et les frais.
    """
    if montant <= 0:
        raise MontantInvalideError(
            "Le montant du retrait doit être supérieur à zéro."
        )

    frais = (montant * 1 + 99) // 100
    montant_total = montant + frais

    if montant_total > solde:
        raise SoldeInsuffisantError(
            f"Solde disponible : {solde} FCFA. "
            f"Montant nécessaire, frais compris : {montant_total} FCFA."
        )

    return solde - montant_total


def transferer(solde: int, montant: int, numero: str) -> int:
    """Effectue un transfert avec des frais de 1 %.

    Lève :
        NumeroInvalideError : si le numéro ne contient pas huit chiffres.
        MontantInvalideError : si le montant est nul ou négatif.
        SoldeInsuffisantError : si le solde ne couvre pas le transfert et les frais.
    """
    if not numero.isdigit() or len(numero) != 8:
        raise NumeroInvalideError(
            "Le numéro du destinataire doit contenir exactement huit chiffres."
        )

    return retirer(solde, montant)
