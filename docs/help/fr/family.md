---
title: Famille
area: fleet
summary: Une Fleet Famille gratuite pour jusqu’à 6 personnes : quand tout le monde est libre, des tâches, des plans et des questions partagés.
covers: family
code: machine/fleet/family.py, machine/fleet/family_questions.py, dashboard.html
order: 6
keywords: family, household, shared to-dos, shopping list
translated: fbabecedae23e1a7
---
## Ce qu’elle permet

- Trouver un créneau : « Quand sommes-nous tous libres samedi ? » Seules les périodes où quelqu’un est occupé sont partagées. Le nom des personnes dont l’agenda est inconnu ou partiellement connu est indiqué ; ces périodes ne sont jamais considérées comme libres.
- Tâches : demandez à un membre de votre famille de faire quelque chose. Cette personne accepte ou refuse.
- Plans : proposez-en un. Tout le monde répond « Ça me va » ou « Je ne peux pas ». « Ça me va » l’ajoute à votre propre agenda Google, sans inviter personne ; Annuler le retire. Si The Machine ne peut modifier aucun de vos agendas, vous recevez un lien pour l’ajouter vous-même.

Aucune question liée au travail ne passe par une Fleet Famille.

## Interroger la Machine de quelqu’un

Dans le panneau de votre famille, sous l’onglet Fleet, choisissez une personne et posez une question : « Des nouvelles au sujet du tapis ? »

- Sa Machine rédige un brouillon à partir de ses messages personnels. Cette personne voit le brouillon et les messages utilisés, peut le modifier, puis l’envoyer. Rien ne vous est transmis avant cela, sauf si elle a défini [Toujours](family.md#always-for-one-person) pour vous.
- La réponse apparaît dans le panneau de votre famille et sous forme de notification. Si personne ne répond au bout de trois jours, le statut **Pas de réponse** s’affiche.
- Un brouillon exclut le travail, les éléments signalés comme sensibles ou privés, ainsi que les codes, les liens et les numéros de compte. Sa Machine fait aussi attention aux cadeaux et aux surprises, mais peut en manquer. En cas de doute, aucun brouillon n’est créé et vous répondez avec vos propres mots.
- Si la question ne porte pas sur un sujet courant concernant le foyer, aucun brouillon n’est créé et aucune recherche n’est effectuée. Vous ne voyez que la question.
- Chaque question qui vous est adressée, ainsi que le contenu exact envoyé, figure dans [Activité](activity.md).
- Vous ne voulez pas recevoir de questions d’une personne ? Définissez **Jamais** pour elle dans le panneau de partage. Elle n’en sera pas informée.
- Une Machine qui n’est pas à jour ne peut pas encore répondre. Vous le verrez.

## Toujours pour une personne

Dans le panneau de partage, **Ajouter une exception** active **Toujours** pour les questions d’une personne. Les réponses simples concernant le foyer lui sont alors envoyées automatiquement, même si elles portent sur quelque chose dont elle n’avait pas encore connaissance.

- Votre accord est demandé pour les sujets suivants : santé, argent, travail, problèmes juridiques, cadeaux et surprises, relations, mots de passe et codes, tout ce qui est privé ou confidentiel, les affaires d’autres personnes ou votre emplacement. En cas de doute aussi. Une exception peut passer inaperçue, alors activez cette option pour une personne à qui vous répondriez de toute façon dans la plupart des cas.
- Vous recevez d’abord une notification avec **Arrêter**. La tâche affiche la réponse et les messages correspondants. Vous pouvez la modifier, choisir **Envoyer maintenant**, **Arrêter** ou **Refuser**. Sinon, elle est envoyée 10 à 18 minutes plus tard. La nuit, elle attend le matin.
- À l’approche des fêtes où l’on offre des cadeaux et de son anniversaire, tout achat ou toute réservation vous demande d’abord votre accord.
- Les réponses proviennent uniquement d’e-mails envoyés par une personne dont votre service de messagerie a vérifié l’identité, ou d’un fil de discussion auquel vous avez participé. Si un message ultérieur change la situation, ou concerne une autre maison, une autre voiture ou une autre personne, votre accord vous est demandé.
- La limite est de 3 par jour. La personne voit que la réponse a été envoyée automatiquement. **Activité** les affiche également, avec **Me demander d’abord** pour désactiver **Toujours**.

## Suggestions d’invitation

Lorsqu’une tâche concerne des projets familiaux avec une personne qui ne fait pas encore partie de votre famille, par exemple « Qui va chercher les enfants mercredi ? », une suggestion d’invitation peut s’afficher.

- **Inviter** affiche son adresse et l’e-mail qu’elle recevrait. Rien n’est envoyé avant que vous sélectionniez **Envoyer l’invitation**. Vous n’avez pas encore de Fleet Famille ? Donnez-lui d’abord un nom.
- Sur une Machine hébergée, tout se passe dans l’application. Sur votre propre ordinateur, votre compte s’ouvre dans un nouvel onglet.
- La même invitation se trouve sur la page de la personne dans le [Graph](graph.md) : **Inviter dans votre Famille**.
- **Pas maintenant** masque la suggestion pendant 90 jours.
- Cette option concerne uniquement les personnes que votre Graph ou vos propres mots identifient comme membres de votre famille. Jamais les contacts professionnels, les personnes qui font déjà partie de votre famille ni celles qui ont une invitation en attente. Une seule suggestion par personne.
- Désactivez cette option dans Paramètres, Général, sous Fleet : **Suggérer d’inviter la famille**.

## Déjà fait

Quand vous recevez tous les deux le même e-mail, la même facture ou le même formulaire et que l’un de vous marque sa tâche comme terminée, la tâche de l’autre affiche « Robin l’a fait · sam. 7 nov. ».

- **Fait** ferme votre tâche. **Toujours utile** la conserve et masque la ligne.
- Aucune tâche n’est fermée automatiquement.
- Un rappel contenant le même lien vers un formulaire est considéré comme la même tâche.
- Seul un code est partagé, jamais la tâche. Désactivez cette option dans le panneau de partage : Tâches déjà effectuées.

## Règles

Par défaut, vos périodes libres et occupées sont partagées, et les tâches, les plans et les questions vous demandent d’abord votre accord. Modifiez ce réglage dans le panneau de partage : consultez les [Règles de partage](sharing-rules.md).

Une Fleet Famille est gratuite. Pour les deux premières Machines hébergées, comptez {price.family_pair} par mois pour les deux ensemble, puis {price.family_seat} par Machine supplémentaire, hors TVA. Consultez [Forfaits et facturation](plans-and-billing.md).
