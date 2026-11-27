# TP05 — Gestion du stock

## Question 8 : Dans trier_par_valeur, avez-vous utilisé sort ou sorted ? Que se serait-il passé avec l'autre ?

J'ai utilisé `sorted()` parce que cette fonction renvoie une nouvelle liste triée sans modifier le stock original.

Si j'avais utilisé `sort()`, le stock original aurait été directement modifié et la fonction aurait renvoyé `None`.

## Question 10 : Votre fonction vendre modifie-t-elle la liste reçue ? Qu'indique sa docstring à ce sujet ?

Oui, la fonction `vendre()` modifie directement la liste reçue en diminuant la quantité de l'article vendu.

Sa docstring indique clairement que la liste reçue est modifiée directement.

## Question 11 : Comment mettre à jour la quantité alors que le tuple est immuable ?

Un tuple ne peut pas être modifié directement. Pour mettre à jour la quantité, je crée un nouveau tuple contenant le nom, le prix et la nouvelle quantité, puis je remplace l'ancien tuple dans la liste.
