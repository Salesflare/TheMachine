---
title: Rapports d’erreur
area: security
summary: En cas de problème, votre Machine indique à l’équipe de The Machine ce qui a échoué et où dans le code. Jamais vos messages, vos noms ou vos adresses.
covers: error-reports
code: error_feed.py, error_words.py, pacing.py, dashboard.html, sw.js
order: 4
translated: cb79f8a995350fdb
---
## De quoi s’agit-il ?

Quand un problème survient dans The Machine, votre Machine envoie à notre équipe une courte note anonyme sur l’erreur. Nous pouvons ainsi la corriger avant que quelqu’un ne la signale. Cette option est activée par défaut et nécessite [The Machine Network](/network).

## Ce qui est envoyé

Uniquement les informations suivantes, pour chaque type d’erreur :

- le type d’erreur, comme `KeyError`, et, pour une erreur dans le service de The Machine, l’étape qui a rencontré le problème ;
- pour une synchronisation ou une page de l’application, le message, après suppression de tout élément spécifique : nombres, identifiants, texte cité, adresses e-mail, liens, chemins d’accès aux fichiers, clés et tout mot pouvant être un nom. Une erreur dans le service lui-même n’envoie aucun message ;
- l’emplacement de l’erreur dans le code de The Machine, jamais un dossier sur votre ordinateur ;
- la version de l’application, le nombre de fois où l’erreur s’est produite, ainsi que la date de sa première et de sa dernière occurrence.

Par exemple : `IndexError.fault_event`, à `machine/faults.py:fault_event:246`, version `05b17ee6ac79`, 1 fois.

## Ce qui n’est jamais envoyé

Le contenu de vos messages, tâches, brouillons ou chats. Les noms, adresses e-mail, numéros de téléphone, liens ou mots de passe. Le compte ou la personne concernés.

## Origine des erreurs

- les tâches en arrière-plan : vérification des nouveaux messages, préparation des tâches, chats, connexions et synchronisations ;
- le tableau de bord, dans votre navigateur ou l’application, y compris les erreurs affichées ;
- les requêtes du tableau de bord qui échouent ou expirent : lesquelles, jamais leur contenu ;
- les tâches de l’agent de programmation qui échouent : uniquement l’outil et le type d’échec, comme une session déconnectée ou une limite d’utilisation atteinte, décrits avec nos propres mots ;
- le court test de votre IA en cas d’échec : l’erreur de l’IA, après suppression de tout élément spécifique.

Une vérification qui s’arrête parce que la limite d’utilisation de votre forfait IA est atteinte n’est pas une erreur et n’est pas envoyée : elle attend la réinitialisation de la limite. Une vérification qui échoue parce que votre IA est déconnectée ne l’est pas non plus : **Vous attend** vous invite à vous connecter à nouveau.

Si Signal, WhatsApp ou Telegram s’arrête jusqu’à ce que vous le reconnectiez, l’événement est compté une seule fois, au moment de l’arrêt, et non à chaque synchronisation. Sa fiche dans **Connexions** vous invite à le reconnecter.

Un connecteur que vous avez ajouté vous-même (votre propre fichier dans `connectors/`) n’envoie que le nom de son service et le libellé de son erreur, comme `notes` et `notes_http: HTTP unauthorized`, afin que nous puissions vous aider à le corriger. Rien d’autre de son code n’est envoyé. Sa fiche de connexion affiche l’erreur complète.

Les répétitions d’une même erreur sont comptabilisées, mais ne sont pas envoyées à nouveau. Au maximum, un lot est envoyé toutes les 10 minutes. Nous les conservons pendant 30 jours.

## Rythme

Quand les limites de votre forfait IA sont presque atteintes, les tâches en arrière-plan attendent afin de laisser de la place à vos propres chats (voir [Votre modèle d’IA](model.md)).

Lorsque les rapports d’erreur sont activés, votre Machine nous indique aussi une fois par jour à quelle fréquence cela s’est produit : pour chaque pause, l’heure, la limite concernée, sa durée et le nombre de tâches en attente. Rien sur la nature de ces tâches.

## Désactiver les rapports

Dans **Paramètres**, ouvrez **Sécurité**, puis désactivez **Envoyer des rapports d’erreur**. Rien de plus n’est enregistré ni envoyé, et les rapports en attente sont supprimés. Les erreurs restent visibles sur votre Machine, qui peut vous proposer une solution.

Voir [Sécurité et confidentialité](security-and-privacy.md).
