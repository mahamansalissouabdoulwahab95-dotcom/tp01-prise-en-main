
"""Fonctions pour le tirage et la formation des groupes."""

import random


def former_groupes(noms: list[str], taille: int) -> list[list[str]]:
    """Mélange les noms et les répartit en groupes de taille indiquée."""
    if taille <= 0:
        raise ValueError("La taille des groupes doit être positive.")

    membres = noms.copy()
    random.shuffle(membres)

    groupes = [
        membres[i:i + taille]
        for i in range(0, len(membres), taille)
    ]

    return equilibrer(groupes)


def equilibrer(groupes: list[list[str]]) -> list[list[str]]:
    """Déplace le membre isolé du dernier groupe vers le groupe précédent."""
    if len(groupes) >= 2 and len(groupes[-1]) == 1:
        groupes[-2].append(groupes[-1][0])
        groupes.pop()

    return groupes
