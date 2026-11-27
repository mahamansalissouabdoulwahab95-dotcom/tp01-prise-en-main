
"""Programme principal de constitution des groupes et du calendrier."""

import argparse
from datetime import date

from tp07_groupes.calendrier import dates_des_jalons, jours_restants
from tp07_groupes.tirage import former_groupes

ETUDIANTS = [
    "Adam Moussa Salima",
    "Issoufou Mamane Falmata",
    "Mahamadou Bizo Hassana",
    "Moctar Saley Maïchatou",
    "Moussa Daouda Chamsiya",
    "Zakara Karidio Roukayatou",
    "Abdou Issakou Mohamed",
    "Amadou Bouzou Laminou",
    "Midou Hima Moustapha",
    "Oumarou Ali Aboubakr",
    "Zakou Mounkaïla Khaled",
    "Djibril Tegama Mohamed",
    "Abarchi Salif Ousmane",
    "Mourtala Agali Abdoulaye",
]

JOURS_FRANCAIS = [
    "lundi",
    "mardi",
    "mercredi",
    "jeudi",
    "vendredi",
    "samedi",
    "dimanche",
]


def main() -> None:
    """Forme les groupes et affiche le calendrier des jalons."""
    parser = argparse.ArgumentParser(
        description="Constitution des groupes du projet intégrateur."
    )
    parser.add_argument(
        "taille",
        nargs="?",
        type=int,
        default=3,
        help="Nombre d'étudiants par groupe (3 par défaut).",
    )
    args = parser.parse_args()

    if args.taille <= 0:
        parser.error("La taille des groupes doit être positive.")

    groupes = former_groupes(ETUDIANTS, args.taille)

    print("\n===== GROUPES DU PROJET INTEGRATEUR =====")
    for numero, groupe in enumerate(groupes, start=1):
        print(f"\nGroupe {numero} :")
        for etudiant in groupe:
            print(f"  - {etudiant}")

    lancement = date(2026, 11, 24)
    aujourd_hui = date.today()

    calendrier = dates_des_jalons(lancement)

    print("\n===== CALENDRIER DES JALONS =====")
    print(f"Aujourd'hui : {aujourd_hui:%d/%m/%Y}")

    for nom, echeance in calendrier.items():
        jour = JOURS_FRANCAIS[echeance.weekday()]
        restant = jours_restants(echeance, aujourd_hui)

        print(
            f"{nom} : {jour} {echeance:%d/%m/%Y} "
            f"({restant} jour(s) restant(s))"
        )


if __name__ == "__main__":
    main()
