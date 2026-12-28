---
title: Rapports d’erreur
area: security
summary: En cas de problème, votre Machine indique à l’équipe de The Machine ce qui a échoué et où dans le code. Jamais vos messages, vos noms ni vos adresses.
covers: error-reports
code: machine/error_feed.py, error_words.py, machine/upkeep/pacing.py, dashboard.html, sw.js
order: 4
translated: 8b0d806689c08c28
---
## De quoi s’agit-il

Quand un problème survient dans The Machine, votre Machine envoie à notre équipe une courte note anonyme sur l’erreur, pour que nous puissions la corriger avant que quelqu’un ne la signale. L’envoi est activé par défaut et nécessite [The Machine Network](/network).

## Données envoyées

Uniquement les éléments suivants, pour chaque type d’erreur :

- le type d’erreur, comme `KeyError`, et, pour une erreur dans le service propre à The Machine, l’étape où elle s’est produite ;
- pour une synchronisation ou une page de l’application, son message après suppression de tout élément spécifique : nombres, identifiants, texte cité, adresses e-mail, liens, chemins de fichiers, clés et tout mot pouvant être un nom. Aucun message n’est envoyé pour une erreur dans le service lui-même ;
- l’emplacement de l’erreur dans le code propre à The Machine, jamais un dossier de votre ordinateur ;
- la version de l’application, le nombre d’occurrences, ainsi que la date de la première et de la dernière occurrence.

Par exemple : `IndexError.fault_event`, à `machine/faults.py:fault_event:246`, version `05b17ee6ac79`, 1 fois.

## Ce qui n’est jamais envoyé

Le contenu de vos messages, tâches, brouillons ou chats. Les noms, adresses e-mail, numéros de téléphone, liens ou mots de passe. Le compte ou la personne concernée.

## Origine des erreurs

- le travail en arrière-plan : vérification des nouveaux messages, préparation des tâches, chats, connexions et synchronisations ;
- le tableau de bord, dans votre navigateur ou l’application, y compris les erreurs qui s’y affichent ;
- les requêtes du tableau de bord qui échouent ou expirent : lesquelles, jamais leur contenu ;
- les tâches des agents de programmation qui échouent : uniquement l’outil et le type d’échec, comme une déconnexion ou une limite d’utilisation, formulés avec nos propres mots ;
- le test rapide de votre IA en cas d’échec : l’erreur de l’IA, après suppression de tout élément spécifique ;
- la mise à jour nocturne sur votre ordinateur, en cas d’échec ou de retard : uniquement l’étape ou la raison.

Une vérification interrompue parce que votre forfait IA a atteint sa limite d’utilisation n’est pas une erreur et n’est pas envoyée : elle attend la réinitialisation. Il en va de même pour une vérification qui échoue parce que votre IA est déconnectée : **Vous attend** vous invite à vous reconnecter. Ce n’est pas non plus une erreur si votre fournisseur refuse votre propre clé API ou si votre compte n’a plus de crédits : **Vous attend** vous indique quoi corriger.

Si Signal, WhatsApp ou Telegram cesse de fonctionner jusqu’à ce que vous le reconnectiez, cela est comptabilisé une seule fois à l’arrêt, et non à chaque synchronisation. Sa carte dans **Connexions** vous invite à le reconnecter.

Un connecteur que vous avez ajouté vous-même (votre propre fichier dans `connectors/`) n’envoie que le nom de son service et le libellé de son erreur, comme `notes` et `notes_http: HTTP unauthorized`, afin que nous puissions vous aider à la corriger. Rien d’autre de son code n’est envoyé. Sa carte de connexion affiche l’erreur complète.

Les occurrences répétées d’une même erreur sont comptabilisées, mais ne sont pas renvoyées. Un seul lot est envoyé toutes les 10 minutes au maximum. Nous les conservons pendant 30 jours.

## Limiter l’envoi

Le travail en arrière-plan attend lorsque les limites de votre forfait IA approchent, pour laisser de la place à vos propres chats (voir [Votre modèle d’IA](model.md)).

Pendant l’envoi des rapports d’erreur, votre Machine nous indique aussi une fois par jour à quelle fréquence cela s’est produit : pour chaque pause, l’heure, la limite concernée, sa durée et le nombre de tâches en attente. Rien sur la nature des tâches.

## Désactiver l’envoi

Dans **Paramètres**, **Sécurité**, désactivez **Aider à améliorer The Machine**. Cela arrête aussi l’envoi des [apprentissages et votes](share-learnings.md) et des sujets de l’aide. Aucune autre donnée n’est enregistrée ni envoyée, et les éléments en attente sont supprimés. Les erreurs restent visibles sur votre Machine, qui peut proposer une solution.

Voir [Sécurité et confidentialité](security-and-privacy.md).
