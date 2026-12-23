---
title: Expéditeurs qui imitent vos contacts
area: security
summary: Les e-mails provenant d’une adresse qui imite celle d’une personne avec qui vous échangez sont signalés dans la tâche correspondante, et aucun brouillon n’est envoyé à cette adresse.
covers: lookalike-senders
code: machine/people/lookalike.py, dashboard/todos-cards.js
order: 5
keywords: phishing, fake address, spoof, scam, impersonation, lookalike domain, fraud
translated: ba66ff211a6befc6
---
## Ce que cette détection repère

Certaines arnaques viennent d’une adresse qui ressemble à une adresse connue : `examp1e.com` au lieu de `example.com`, `example-billing.com`, à une lettre près ou avec deux lettres interverties. The Machine compare le domaine de chaque expéditeur à ceux avec lesquels vous échangez déjà.

Entre deux adresses qui se ressemblent, la véritable est celle à laquelle vous avez écrit, que vous avez rencontrée ou que vous avez configurée vous-même, même si l’autre vous a écrit en premier. Si aucune ne se distingue ainsi, la plus récente est considérée comme une imitation.

Un même nom avec une autre extension, comme `example.nl` à côté de `example.com`, désigne la même organisation, pas une imitation. Les services de messagerie gratuits comme gmail.com ne sont jamais concernés.

## Dans une tâche

Une tâche concernant un tel message l’indique clairement, par exemple : « Ce n’est pas Alex. Le message vient de examp1e.com, pas de example.com. » L’expéditeur s’affiche avec son adresse seule, sans photo ni lien vers la personne qu’il imite.

## Ce que The Machine ne fera pas

- Elle ne donne jamais de rôle à un expéditeur qui imite quelqu’un dans votre Graph, et ne fait jamais de son domaine l’organisation d’un projet.
- Elle ne le fusionne jamais avec la personne qu’il imite, même s’il écrit dans la même conversation sous le même nom, et ne le suggère jamais sous **Même personne ?**.
- Une réponse qu’elle prépare est envoyée à l’adresse enregistrée, pas à celle de l’imitateur.

C’est toujours vous qui décidez : vous pouvez quand même lui attribuer un rôle, le fusionner avec une autre personne ou écrire à n’importe quelle adresse.
