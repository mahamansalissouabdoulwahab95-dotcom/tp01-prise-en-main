# TP08 — Compte de paiement mobile

## Présentation

Ce projet consiste à développer un compte de paiement mobile en Python.

Il permet de consulter le solde, déposer de l'argent, retirer de l'argent et effectuer des transferts.

Le programme utilise des exceptions personnalisées pour gérer les erreurs sans interrompre son fonctionnement.

## Organisation des fichiers

- `erreurs.py` : définit les exceptions personnalisées.
- `operations.py` : contient les fonctions de dépôt, retrait et transfert.
- `saisie.py` : contrôle la saisie des montants.
- `main.py` : contient le menu principal et l'historique.

## Réponses aux questions

### Question 8 — Gestion des exceptions

1. **Montant en lettres :** la fonction `saisir_montant` capture `ValueError` et redemande la saisie. Elle ne laisse pas cette erreur remonter au menu.

2. **Montant négatif :** la fonction `deposer` ou `retirer` lève `MontantInvalideError`. La fonction `main` capture cette erreur avec `except CompteError`.

3. **Retrait supérieur au solde :** la fonction `retirer` lève `SoldeInsuffisantError`. La fonction `main` capture cette erreur avec `except CompteError`.

4. **Numéro de sept chiffres :** la fonction `transferer` lève `NumeroInvalideError`. La fonction `main` capture cette erreur avec `except CompteError`.

5. **Ctrl+C :** Python déclenche `KeyboardInterrupt`. La fonction `main` capture cette interruption et termine proprement le programme.

### Question 9 — Différence entre CompteError et Exception

Avec `except CompteError`, seules les erreurs prévues par notre application sont capturées.

Avec `except Exception`, les erreurs de programmation, comme `NameError`, `KeyError` ou `TypeError`, sont également capturées.

L'utilisateur risque alors de ne pas voir la véritable origine du problème.

**Conclusion :** il est préférable de capturer les exceptions spécifiques de l'application afin de ne pas masquer les erreurs de programmation.
