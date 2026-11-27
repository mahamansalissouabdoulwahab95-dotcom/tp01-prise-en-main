# TP02 — Ticket de caisse

**Nom :** À compléter  
**Prénom :** À compléter  
**Université :** Université Islamique du Niger  
**Année universitaire :** 2026-2027

## Question 5 — Saisie de 850,5 pour le prix

Le programme utilise `int(input(...))` pour convertir le prix saisi en entier.
Si l'on saisit `850,5`, Python déclenche une erreur `ValueError`, car la chaîne
`"850,5"` ne représente pas un nombre entier valide pour `int()`.

**Dernière ligne exacte du message d'erreur :** à recopier après avoir exécuté
le programme sur Kali Linux.

## Question 6 — Retirer provisoirement `int()` autour de la quantité

Si on remplace provisoirement :

```python
quantite = int(input("Quantité achetée : "))
```

par :

```python
quantite = input("Quantité achetée : ")
```

et qu'on saisit `6`, le programme ne s'arrête pas au moment de la saisie.
La variable `quantite` contient alors le texte `"6"` (type `str`).
L'erreur apparaît plus tard au calcul `prix_unitaire * quantite` : Python
ne peut pas multiplier un entier par une chaîne de caractères dans ce contexte.

**Ligne où le programme s'arrête :** à confirmer sur le terminal après le test.
Il ne s'arrête pas plus tôt parce que `input()` accepte le texte saisi et le
renvoie comme chaîne sans le convertir en nombre.

Après le test, remettre `int()` autour de `input()`.

## Question 7 — Séparateur de milliers

Les montants sont formatés avec `f"{montant:,}"`, puis la virgule est remplacée
par une espace avec `.replace(",", " ")`. Exemple : `5100` devient `5 100`.

## Justification de la remise entière

La remise est calculée avec `int(montant_brut * TAUX_REMISE)`.
La fonction `int()` convertit le résultat en entier de francs CFA en supprimant
la partie décimale.

## Vérification

Exemple du sujet : prix unitaire 850 FCFA, quantité 6.
- Montant brut : 5 100 FCFA
- Remise de 5 % : 255 FCFA
- Net à payer : 4 845 FCFA
