---
title: Rapports d’erreur
area: security
summary: Quand quelque chose ne fonctionne pas, votre Machine indique à l’équipe de The Machine ce qui a échoué et où dans le code. Jamais vos messages, vos noms ni vos adresses.
covers: error-reports
code: error_feed.py, error_words.py, pacing.py, dashboard.html, sw.js
order: 4
translated: 14aa05877f25473b
---
## De quoi s’agit-il ?

Quand quelque chose ne fonctionne pas dans The Machine, votre Machine envoie à notre équipe une courte note anonyme sur l’erreur, pour que nous puissions la corriger avant que quelqu’un ne la signale. Cette option est activée par défaut et nécessite [The Machine Network](/network).

## Ce qui est envoyé

Uniquement les éléments suivants, pour chaque type d’erreur :

- le type d’erreur, comme `KeyError`, et, pour une erreur dans le service de The Machine, l’étape où elle s’est produite ;
- pour une synchronisation ou une page de l’app, le message expurgé de toute information précise : nombres, identifiants, texte cité, adresses e-mail, liens, chemins de fichiers, clés et tout mot pouvant être un nom. Aucune information n’est envoyée pour une erreur du service lui-même ;
- l’endroit du code propre à The Machine où l’erreur s’est produite, jamais un dossier de votre ordinateur ;
- la version de l’app, le nombre d’occurrences, et les dates de la première et de la dernière occurrence.

Par exemple : `IndexError.fault_event`, à `machine/faults.py:fault_event:246`, version `05b17ee6ac79`, 1 fois.

## Ce qui n’est jamais envoyé

Le contenu de vos messages, tâches, brouillons ou chats. Les noms, adresses e-mail, numéros de téléphone, liens ou mots de passe. Le compte ou la personne concernés.

## D’où viennent les erreurs

- du travail en arrière-plan : vérification des nouveaux messages, préparation des tâches, chat, connexions et synchronisations ;
- du tableau de bord, dans votre navigateur ou dans l’app, y compris les erreurs affichées ;
- des requêtes du tableau de bord qui échouent ou expirent : laquelle, jamais ce qu’elle a envoyé ;
- des tâches d’agents de programmation qui échouent : uniquement l’outil et le type d’échec ;
- du court test de votre IA en cas d’échec : l’erreur de l’IA, expurgée de toute information précise.

Un contrôle interrompu parce que votre forfait IA a atteint sa limite d’utilisation n’est pas une erreur et n’est pas envoyé : il attend la réinitialisation de la limite. Ce n’est pas non plus une erreur si le contrôle échoue parce que votre session IA est déconnectée : **Vous attend** vous invite à vous reconnecter.

Quand Signal, WhatsApp ou Telegram cesse de fonctionner jusqu’à ce que vous le reconnectiez, l’incident est compté une fois, au moment où il se produit, et non à chaque synchronisation. Sa carte dans **Connexions** vous invite à le reconnecter.

Un connecteur que vous avez ajouté vous-même (votre propre fichier dans `connectors/`) envoie uniquement le nom de son service et le libellé de son erreur, comme `notes` et `notes_http: HTTP unauthorized`, pour que nous puissions vous aider à le corriger. Rien d’autre provenant de son code. Sa carte de connexion affiche l’erreur complète.

Les erreurs identiques qui se répètent sont comptées, mais ne sont pas renvoyées. Au maximum, un lot est envoyé toutes les 10 minutes. Nous les conservons pendant 30 jours.

## Gestion de la charge

Le travail en arrière-plan est mis en pause lorsque les limites de votre forfait IA sont presque atteintes, afin de laisser de la place à vos propres chats (voir [Votre modèle d’IA](model.md)).

Lorsque les rapports d’erreur sont activés, votre Machine nous indique aussi une fois par jour la fréquence de ces pauses : pour chaque pause, l’heure, la limite concernée, sa durée et le nombre de tâches en attente. Aucune information sur la nature des tâches n’est envoyée.

## Désactiver l’envoi

Dans **Paramètres**, sous **Sécurité**, désactivez **Envoyer des rapports d’erreur**. Plus rien n’est enregistré ni envoyé, et les rapports en attente sont supprimés. Les erreurs restent visibles sur votre Machine, qui peut vous proposer une solution.

Voir [Sécurité et confidentialité](security-and-privacy.md).
