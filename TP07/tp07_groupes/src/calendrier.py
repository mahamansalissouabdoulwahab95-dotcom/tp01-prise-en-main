
"""Fonctions de calcul des dates du calendrier du projet."""

from datetime import date, timedelta


def dates_des_jalons(lancement: date) -> dict[str, date]:
    """Calcule les dates des différents jalons du projet."""
    return {
        "Lancement": lancement,
        "Jalon 1": lancement + timedelta(weeks=2),
        "Jalon 2": lancement + timedelta(weeks=4),
        "Jalon 3": lancement + timedelta(weeks=6),
        "Soutenance": lancement + timedelta(weeks=7),
    }


def jours_restants(echeance: date, aujourdhui: date) -> int:
    """Calcule le nombre de jours entre aujourd'hui et une échéance."""
    return (echeance - aujourdhui).days
