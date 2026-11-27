# TP noté — Chapitre 6 : Dictionnaires, ensembles et compréhensions

**Université Islamique du Niger** — Programmation Python, Bachelor 3 — 2026-2027
**Durée :** 1 heure — **Barème :** /20 — compte dans le contrôle continu

## Consignes

- Projet : `tp06_ventes`. Travail individuel ; les documents du cours sont autorisés.
- Toutes les fonctions sont documentées (docstring) et annotées.
- Aucune fonction de calcul ne contient `input` ni `print`.
- Pas de variable globale en dehors des constantes.
- À rendre en fin de séance : le fichier `main.py`.

## Données

La boutique a enregistré ses ventes de la semaine. Chaque vente est un tuple
`(jour, client, article, quantite, prix_unitaire)`.

Recopiez les données suivantes dans une fonction `creer_ventes` qui les renvoie.

```python
VENTES = [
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
```

## Partie A — Dictionnaires (8 points)

1. `chiffre_par_article(ventes) -> dict[str, int]` renvoie le montant total vendu
   pour chaque article. **(3 points)**
2. `chiffre_par_client(ventes) -> dict[str, int]` renvoie le montant total dépensé
   par chaque client. **(2 points)**
3. `articles_par_client(ventes) -> dict[str, list[str]]` renvoie, pour chaque
   client, la liste sans doublon et triée des articles qu'il a achetés. **(3 points)**

## Partie B — Ensembles (5 points)

1. `clients_du_jour(ventes, jour) -> set[str]` renvoie l'ensemble des clients venus
   ce jour-là. **(2 points)**
2. `clients_fideles(ventes, jours) -> set[str]` renvoie les clients venus chacun
   des jours de la liste. **(3 points)**

## Partie C — Compréhensions (4 points)

1. Écrivez, **chacune en une seule compréhension** : **(3 points)**
   - la liste des ventes dont le montant dépasse 3 000 FCFA ;
   - l'ensemble des articles vendus ;
   - le dictionnaire associant à chaque article son prix unitaire.
2. `meilleur_client(ventes) -> str` renvoie le nom du client qui a le plus dépensé,
   en vous appuyant sur une fonction précédente. **(1 point)**

## Partie D — Programme principal et qualité (3 points)

1. La fonction `main` affiche, proprement présentés : **(2 points)**
   - le chiffre d'affaires par article, du plus élevé au plus faible ;
   - le meilleur client et le montant de ses achats ;
   - les articles achetés par chaque client ;
   - les clients venus à la fois lundi, mardi et mercredi.
2. Lisibilité, noms, docstrings, annotations, absence de variable globale en dehors
   des constantes. **(1 point)**
