# TP03 — Gestion d'une caisse

## Question 7 : Avez-vous utilisé while ou for pour la saisie des articles ? Justifiez en une phrase.

J'ai utilisé la boucle `while` parce que le nombre d'articles à saisir n'est pas connu à l'avance. La saisie continue jusqu'à ce que l'utilisateur valide un nom d'article vide.

## Question 8 : Que se passe-t-il si l'on valide un nom vide dès le premier article ? Votre programme affiche-t-il un récapitulatif sensé ? Corrigez-le si nécessaire.

Si l'utilisateur valide un nom vide dès le premier article, la boucle s'arrête immédiatement. Le programme affiche un récapitulatif avec zéro article et un montant total de 0 FCFA.

Ce récapitulatif reste cohérent, mais il est préférable d'afficher un message indiquant qu'aucun article n'a été enregistré.

On peut ajouter cette condition avant le récapitulatif :

```python
if nombre_articles == 0:
    print("Aucun article enregistré.")
```
