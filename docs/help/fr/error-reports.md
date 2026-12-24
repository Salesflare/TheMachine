---
title: Rapports d’erreur
area: security
summary: En cas de problème, votre Machine indique à l’équipe The Machine ce qui a échoué et où dans le code. Jamais vos messages, vos noms ni vos adresses.
covers: error-reports
code: error_feed.py, error_words.py, machine/upkeep/pacing.py, dashboard.html, sw.js
order: 4
translated: 7a625ebd267ef0ac
---
## De quoi s’agit-il ?

Quand un problème survient dans The Machine, votre Machine envoie à notre équipe une courte note anonyme sur l’erreur, pour que nous puissions la corriger avant que quelqu’un ne la signale. Cette option est activée par défaut et nécessite [The Machine Network](/network).

## Ce qui est envoyé

Uniquement les éléments suivants, pour chaque type d’erreur :

- le type d’erreur, comme `KeyError`, et, pour une erreur dans le service The Machine, l’étape qui l’a rencontrée ;
- pour une synchronisation ou une page de l’application, son message expurgé de toute information précise : nombres, identifiants, texte cité, adresses e-mail, liens, chemins d’accès aux fichiers, clés et tout mot pouvant être un nom. En cas d’erreur dans le service lui-même, aucun message n’est envoyé ;
- l’endroit où l’erreur s’est produite dans le code de The Machine, jamais dans un dossier de votre ordinateur ;
- la version de l’application, le nombre d’occurrences et les dates de la première et de la dernière occurrence.

Par exemple : `IndexError.fault_event`, à `machine/faults.py:fault_event:246`, version `05b17ee6ac79`, 1 fois.

## Ce qui n’est jamais envoyé

Le contenu de vos messages, tâches, brouillons ou chats. Les noms, adresses e-mail, numéros de téléphone, liens ou mots de passe. Le compte ou la personne concernés.

## Origine des erreurs

- les tâches en arrière-plan : vérification des nouveaux messages, préparation des tâches, chats, connexions et synchronisations ;
- le tableau de bord, dans votre navigateur ou dans l’application, y compris les erreurs qui s’y affichent ;
- les requêtes du tableau de bord qui échouent ou expirent : lesquelles, jamais leur contenu ;
- les tâches de l’agent de programmation qui échouent : uniquement l’outil et le type d’échec, comme une déconnexion ou une limite d’utilisation, formulés avec nos propres termes ;
- le bref test de votre IA en cas d’échec : l’erreur de l’IA, expurgée de toute information précise ;
- la mise à jour nocturne sur votre ordinateur, en cas d’échec ou de retard : uniquement l’étape ou la raison.

Une vérification interrompue parce que votre forfait IA a atteint sa limite d’utilisation n’est pas une erreur et n’est pas envoyée : elle attend la réinitialisation de la limite. Ce n’est pas non plus une erreur si votre IA est déconnectée : **Vous attend** vous demande de vous reconnecter. Il en va de même si votre fournisseur refuse votre propre clé API ou si votre compte n’a plus de crédits : **Vous attend** vous indique quoi corriger.

Quand Signal, WhatsApp ou Telegram s’interrompt et que vous devez le reconnecter, l’événement est comptabilisé une seule fois, au moment de l’interruption, et non à chaque synchronisation. La fiche correspondante dans **Connexions** vous demande de le reconnecter.

Un connecteur que vous avez ajouté vous-même (votre propre fichier dans `connectors/`) n’envoie que le nom de son service et le libellé de son erreur, comme `notes` et `notes_http: HTTP unauthorized`, afin que nous puissions vous aider à la corriger. Rien d’autre provenant de son code n’est envoyé. Sa fiche de connexion affiche l’erreur complète.

Les répétitions d’une même erreur sont comptabilisées, sans être renvoyées. Un lot est envoyé au maximum toutes les 10 minutes. Nous les conservons pendant 30 jours.

## Gestion du rythme

Les tâches en arrière-plan sont mises en attente quand les limites de votre forfait IA sont presque atteintes, afin de laisser de la marge pour vos propres chats (voir [Votre modèle d’IA](model.md)).

Lorsque les rapports d’erreur sont activés, votre Machine nous indique aussi une fois par jour combien de fois cela s’est produit : pour chaque pause, l’heure, la limite concernée, sa durée et le nombre de tâches mises en attente. Rien sur la nature des tâches.

## Désactiver

Dans **Paramètres**, ouvrez **Sécurité**, puis désactivez **Envoyer des rapports d’erreur**. Plus rien n’est enregistré ni envoyé, et les rapports en attente sont supprimés. Les erreurs restent visibles sur votre Machine, qui peut vous proposer une solution.

Voir [Sécurité et confidentialité](security-and-privacy.md).
