
"""Exceptions personnalisées du compte de paiement mobile."""


class CompteError(Exception):
    """Erreur générale du compte de paiement mobile."""


class MontantInvalideError(CompteError):
    """Le montant saisi est invalide."""


class SoldeInsuffisantError(CompteError):
    """Le solde disponible ne permet pas cette opération."""


class PlafondDepasseError(CompteError):
    """Le plafond maximal du compte est dépassé."""


class NumeroInvalideError(CompteError):
    """Le numéro du destinataire doit contenir huit chiffres."""
