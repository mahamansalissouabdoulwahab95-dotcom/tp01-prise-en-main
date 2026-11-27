# TP04 — Gestion de caisse avec fonctions

## Question 11

**1. Les résultats des tests sont-ils ceux attendus ?**

Oui, les résultats sont corrects :

- Pour 10 000 FCFA, la remise est de 0 FCFA, car le montant est inférieur à 20 000 FCFA.
- Pour 30 000 FCFA, la remise est de 1 500 FCFA, soit 5 %.
- Pour 60 000 FCFA, la remise est de 6 000 FCFA, soit 10 %.

**2. Pourquoi cet essai aurait-il été impossible avec la version du TP précédent ?**

Dans la version précédente, le programme était écrit directement dans le programme principal et les calculs n'étaient pas organisés dans des fonctions indépendantes. Il était donc impossible d'importer directement `calculer_remise` pour la tester séparément. Grâce aux fonctions et à la condition `if __name__ == "__main__":`, nous pouvons maintenant importer et tester chaque fonction sans exécuter automatiquement le programme principal.
