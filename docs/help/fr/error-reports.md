---
title: Rapports d’erreur
area: security
summary: En cas de problème, votre Machine indique à l’équipe de The Machine ce qui a échoué et où dans le code. Jamais vos messages, vos noms ou vos adresses.
covers: error-reports
code: error_feed.py, error_words.py, pacing.py, dashboard.html, sw.js
order: 4
translated: da0ef0291f378c40
---
## De quoi s’agit-il ?

Quand un problème survient dans The Machine, votre Machine envoie à notre équipe une courte note anonyme sur l’erreur, afin que nous puissions la corriger avant que quelqu’un ne la signale. Cette option est activée par défaut et nécessite [The Machine Network](/network).

## Quelles données sont envoyées ?

Uniquement les éléments suivants, pour chaque type d’erreur :

- le type d’erreur, comme `KeyError`, et, en cas d’erreur dans le service de The Machine, l’étape où elle s’est produite ;
- pour une synchronisation ou la page de l’application, le message d’erreur, après suppression de tout élément spécifique : nombres, identifiants, texte entre guillemets, adresses e-mail, liens, chemins de fichiers, clés et tout mot pouvant être un nom. En cas d’erreur dans le service lui-même, aucun message n’est envoyé ;
- l’endroit où l’erreur s’est produite dans le code de The Machine, jamais dans un dossier de votre ordinateur ;
- la version de l’application, le nombre d’occurrences, ainsi que la date de la première et de la dernière occurrence.

Par exemple : `IndexError.fault_event`, à `machine/faults.py:fault_event:246`, version `05b17ee6ac79`, 1 fois.

## Quelles données ne sont jamais envoyées ?

Le contenu de vos messages, tâches, brouillons ou chats. Les noms, adresses e-mail, numéros de téléphone, liens ou mots de passe. Le compte ou la personne concernée.

## D’où viennent les erreurs ?

- des tâches en arrière-plan : vérification des nouveaux messages, préparation des tâches, chats, connexions et synchronisations ;
- du tableau de bord, dans votre navigateur ou l’application, y compris les erreurs qui vous ont été affichées ;
- des requêtes du tableau de bord qui échouent ou expirent : laquelle, jamais ce qu’elle a envoyé ;
- des tâches d’agents de programmation qui échouent : uniquement l’outil et le type d’échec, comme une session fermée ou une limite d’utilisation atteinte, formulés avec nos propres mots ;
- du test rapide de votre IA en cas d’échec : l’erreur de l’IA, après suppression de tout élément spécifique ;
- de la mise à jour nocturne sur votre ordinateur, en cas d’échec ou de retard : uniquement l’étape ou la raison.

Une vérification interrompue parce que la limite d’utilisation de votre forfait IA est atteinte n’est pas une erreur et n’est pas envoyée : elle attend la réinitialisation de la limite. Même chose si elle échoue parce que votre IA est déconnectée : **Vous attend** vous invite à vous reconnecter.

Si Signal, WhatsApp ou Telegram s’interrompt jusqu’à ce que vous le reconnectiez, cela est compté une seule fois au moment de l’interruption, et non à chaque synchronisation. Sa carte dans **Connexions** vous invite à le reconnecter.

Un connecteur que vous avez ajouté vous-même (votre propre fichier dans `connectors/`) envoie uniquement le nom de son service et le libellé de son erreur, comme `notes` et `notes_http: HTTP unauthorized`, afin que nous puissions vous aider à la corriger. Rien d’autre provenant de son code n’est envoyé. Sa carte de connexion affiche l’erreur complète.

Les occurrences répétées d’une même erreur sont comptabilisées, mais ne sont pas envoyées à nouveau. Un seul lot peut être envoyé toutes les 10 minutes. Nous les conservons pendant 30 jours.

## Limiter les tâches

Les tâches en arrière-plan attendent lorsque les limites de votre forfait IA sont presque atteintes, afin de laisser de la place à vos propres chats (voir [Votre modèle d’IA](model.md)).

Lorsque les rapports d’erreur sont activés, votre Machine nous indique aussi une fois par jour la fréquence de ces pauses : pour chaque pause, l’heure, la limite concernée, sa durée et le nombre de tâches en attente. Rien n’indique la nature de ces tâches.

## Désactiver les rapports

Dans **Paramètres**, **Sécurité**, désactivez **Envoyer des rapports d’erreur**. Aucune autre donnée n’est enregistrée ni envoyée, et les données en attente sont supprimées. Les erreurs restent visibles sur votre Machine, qui peut proposer une solution.

Voir [Sécurité et confidentialité](security-and-privacy.md).
