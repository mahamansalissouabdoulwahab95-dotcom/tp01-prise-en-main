# TP07 — Groupes et calendrier

## Présentation

Ce projet permet de constituer des groupes d'étudiants de manière aléatoire et de gérer le calendrier des jalons d'un projet intégrateur.

Il est organisé en plusieurs modules :

- `tirage.py` : formation et équilibrage des groupes.
- `calendrier.py` : calcul des dates des jalons et des jours restants.
- `main.py` : programme principal et affichage des résultats.

## Exécution du programme

Pour lancer le programme avec une taille de groupe de 3 :

```bash
uv run groupes
```

Pour choisir une taille de groupe de 4 :

```bash
uv run groupes 4
```

La taille par défaut est de 3 étudiants par groupe.

## Partie D — Questions

### Question 1 — Comparaison des tirages

Après trois exécutions du programme, les groupes obtenus sont différents.

Cela s'explique par l'utilisation de `random.shuffle()`, qui mélange aléatoirement la liste des étudiants avant de former les groupes.

La fonction `random.seed()` permet de fixer une valeur de départ pour le générateur aléatoire. Ainsi, le même mélange peut être reproduit lors de plusieurs exécutions.

On utilise `random.seed()` lorsqu'on veut obtenir des résultats reproductibles, par exemple pour les tests. On ne le fixe pas lorsqu'on souhaite effectuer un nouveau tirage aléatoire à chaque exécution.

### Question 2 — Paramètre aujourdhui

La fonction `jours_restants()` reçoit la date d'aujourd'hui comme paramètre au lieu d'utiliser directement `date.today()`.

Cela permet de rendre la fonction plus facile à tester, car on peut lui transmettre des dates précises et vérifier les résultats sans dépendre de la date réelle du système.

On peut ainsi tester différents cas avec des dates précises.

### Question 3 — Utilisation de Ruff

Ruff est un outil qui analyse le code Python pour détecter les problèmes de style, les erreurs courantes et les mauvaises pratiques.

La commande utilisée est :

```bash
uv run ruff check .
```

Lors de la première vérification, Ruff a détecté deux erreurs `I001` concernant l'organisation des imports dans les fichiers `main.py`.

Pour corriger automatiquement ces erreurs, j'ai utilisé :

```bash
uv run ruff check . --fix
```

Résultat :

```text
Found 2 errors (2 fixed, 0 remaining).
```

J'ai ensuite relancé la vérification :

```bash
uv run ruff check .
```

Résultat final :

```text
All checks passed!
```

Cela confirme que Ruff ne détecte plus d'erreur dans le projet.

## Conclusion

Ce TP m'a permis d'apprendre à organiser un projet Python en plusieurs modules, à utiliser le module `random`, à manipuler les dates avec `datetime` et à utiliser les arguments de la ligne de commande.

J'ai également découvert l'utilité de Ruff pour améliorer la qualité du code Python.
