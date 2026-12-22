---
title: Rapports d’erreur
area: security
summary: En cas de problème, votre Machine indique à l’équipe The Machine ce qui a échoué et où dans le code. Jamais le contenu de vos messages, ni aucun nom ou adresse.
covers: error-reports
code: error_feed.py, error_words.py, pacing.py, dashboard.html, sw.js
order: 4
translated: e0deabf5ef852e6f
---
## De quoi s’agit-il

Quand un problème survient dans The Machine, votre Machine envoie à notre équipe une courte note anonyme sur l’erreur, pour que nous puissions la corriger avant que quelqu’un ne la signale. Cette option est activée par défaut et nécessite [The Machine Network](/network).

## Ce qui est envoyé

Uniquement les données suivantes, selon le type d’erreur :

- le type d’erreur, comme `KeyError`, et, en cas d’erreur dans le service de The Machine, l’étape qui l’a rencontrée ;
- en cas d’erreur de synchronisation ou sur la page de l’application, son message expurgé de toute information précise : nombres, identifiants, texte cité, adresses e-mail, liens, chemins de fichiers, clés et tout mot pouvant correspondre à un nom. En cas d’erreur dans le service lui-même, aucun message n’est envoyé ;
- l’endroit du code de The Machine où l’erreur s’est produite, jamais un dossier de votre ordinateur ;
- la version de l’application, la fréquence de l’erreur, ainsi que ses dates de première et de dernière occurrence.

Par exemple : `IndexError.fault_event`, à `machine/faults.py:fault_event:246`, version `05b17ee6ac79`, 1 fois.

## Ce qui n’est jamais envoyé

Le contenu de vos messages, tâches, brouillons ou chats. Les noms, adresses e-mail, numéros de téléphone, liens ou mots de passe. Le compte ou la personne concernés.

## D’où viennent les erreurs

- des tâches en arrière-plan : vérification des nouveaux messages, préparation des tâches, chats, connexions et synchronisations ;
- du tableau de bord, dans votre navigateur ou l’application, y compris les erreurs affichées ;
- des requêtes du tableau de bord qui échouent ou expirent : lesquelles, jamais leur contenu ;
- des tâches des agents de codage qui échouent : uniquement l’outil et le type d’échec, par exemple une session déconnectée ou une limite d’utilisation atteinte, avec nos propres termes ;
- du bref test de votre IA lorsqu’il échoue : l’erreur de l’IA, expurgée de toute information précise ;
- de la mise à jour nocturne sur votre ordinateur lorsqu’elle échoue ou prend du retard : uniquement l’étape ou la raison.

Une vérification interrompue parce que vous avez atteint la limite d’utilisation de votre forfait IA n’est pas une erreur et n’est pas envoyée : elle attend la réinitialisation. Ce n’est pas non plus une erreur si la vérification échoue parce que votre IA est déconnectée : **Vous attend** vous invite à vous reconnecter. Il en va de même si votre fournisseur refuse votre propre clé API ou si son compte n’a plus de crédits : **Vous attend** vous indique quoi corriger.

Quand Signal, WhatsApp ou Telegram cesse de fonctionner jusqu’à ce que vous le reconnectiez, cela est compté une seule fois au moment de l’arrêt, et non à chaque synchronisation. Sa fiche dans **Connexions** vous invite à le reconnecter.

Un connecteur que vous avez ajouté vous-même (votre propre fichier dans `connectors/`) n’envoie que le nom de son service et le libellé de son erreur, comme `notes` et `notes_http: HTTP unauthorized`, pour que nous puissions vous aider à le corriger. Rien d’autre de son code n’est envoyé. Sa fiche de connexion affiche l’erreur complète.

Les erreurs identiques sont comptabilisées, mais ne sont pas envoyées à nouveau. Au maximum, un lot est envoyé toutes les 10 minutes. Nous les conservons pendant 30 jours.

## Rythme

Les tâches en arrière-plan sont mises en attente lorsque les limites de votre forfait IA sont presque atteintes, afin de laisser de la place à vos propres chats (voir [Votre modèle d’IA](model.md)).

Lorsque les rapports d’erreur sont activés, votre Machine nous indique aussi une fois par jour à quelle fréquence cela s’est produit : pour chaque pause, l’heure, la limite concernée, sa durée et le nombre de tâches en attente. Rien sur la nature des tâches.

## Désactiver

Dans **Paramètres**, **Sécurité**, désactivez **Envoyer des rapports d’erreur**. Plus rien n’est enregistré ni envoyé, et les données en attente sont supprimées. Les erreurs continuent de s’afficher sur votre Machine, qui peut proposer une solution.

Voir [Sécurité et confidentialité](security-and-privacy.md).
