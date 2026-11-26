
"""Programme de calcul de moyenne pondérée."""


def main() -> None:
    """Exécute le calcul et affiche les résultats."""
    nom_module = "Programmation Python"

    note_controle = 14
    note_projet = 16
    note_examen = 12

    # Calcul de la moyenne pondérée
    moyenne = (
        note_controle * 0.20
        + note_projet * 0.20
        + note_examen * 0.60
    )

    # Affichage des résultats
    print("Module :", nom_module)
    print("Note de contrôle continu :", note_controle)
    print("Note de projet :", note_projet)
    print("Note d'examen :", note_examen)
    print("Moyenne pondérée :", moyenne)

    if moyenne >= 10:
        print("Module validé")
    else:
        print("Module non validé")
