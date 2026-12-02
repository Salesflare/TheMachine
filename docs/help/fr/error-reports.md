---
title: Rapports d’erreur
area: security
summary: En cas de problème, votre Machine indique à l’équipe de The Machine ce qui a échoué et où dans le code. Jamais vos messages, vos noms ni vos adresses.
covers: error-reports
code: error_feed.py, error_words.py, pacing.py, dashboard.html, sw.js
order: 4
translated: 43c733744b51931a
---
## Ce que c’est

Quand un élément de The Machine cesse de fonctionner, votre Machine envoie à notre équipe un bref signalement anonyme de l’erreur, pour que nous puissions la corriger avant que quelqu’un ne la signale. Cette option est activée par défaut et nécessite [The Machine Network](/network).

## Ce qui est envoyé

Uniquement les éléments suivants, selon le type d’erreur :

- le type d’erreur, comme `KeyError`, et, pour une erreur dans le service de The Machine, l’étape où elle s’est produite ;
- pour une synchronisation ou la page de l’application, le message d’erreur après suppression de toute information spécifique : nombres, identifiants, texte cité, adresses e-mail, liens, chemins de fichiers, clés et tout mot pouvant être un nom. Une erreur dans le service lui-même n’envoie aucun message ;
- l’endroit où l’erreur s’est produite dans le code de The Machine, jamais un dossier de votre ordinateur ;
- la version de l’application, le nombre de fois où l’erreur s’est produite, ainsi que la première et la dernière fois.

Par exemple : `IndexError.fault_event`, à `machine/faults.py:fault_event:246`, version `05b17ee6ac79`, 1 fois.

## Ce qui n’est jamais envoyé

Le contenu de vos messages, tâches, brouillons ou chats. Les noms, adresses e-mail, numéros de téléphone, liens ou mots de passe. Le compte ou la personne concernés.

## D’où viennent les erreurs

- les tâches en arrière-plan : vérification des nouveaux messages, préparation des tâches, chats, Connexions et synchronisations ;
- le tableau de bord, dans votre navigateur ou l’application, y compris les erreurs affichées ;
- les requêtes du tableau de bord qui échouent ou expirent : lesquelles, jamais leur contenu ;
- les tâches de l’agent de programmation qui échouent : uniquement l’outil et le type d’échec ;
- le bref test de votre IA en cas d’échec : l’erreur de l’IA, après suppression de toute information spécifique.

Une vérification interrompue parce que la limite d’utilisation de votre forfait IA est atteinte n’est pas une erreur et n’est pas envoyée : elle attend la réinitialisation. Même chose si elle échoue parce que votre IA est déconnectée : **Vous attend** vous demande de vous reconnecter.

Un connecteur que vous avez ajouté vous-même (votre propre fichier dans `connectors/`) envoie uniquement le nom de son service et le libellé de son erreur, comme `notes` et `notes_http: HTTP unauthorized`, pour que nous puissions vous aider à la corriger. Rien d’autre de son code n’est envoyé. Sa fiche de connexion affiche l’erreur complète.

Les occurrences répétées d’une même erreur sont comptabilisées, mais ne sont pas envoyées à nouveau. Un lot est envoyé au maximum toutes les 10 minutes. Nous les conservons pendant 30 jours.

## Fréquence d’envoi

Les tâches en arrière-plan sont mises en pause quand les limites de votre forfait IA approchent, afin de laisser de la place à vos propres chats (voir [Votre modèle d’IA](model.md)).

Lorsque les rapports d’erreur sont activés, votre Machine nous indique aussi une fois par jour la fréquence de ces pauses : pour chaque pause, l’heure, la limite concernée, sa durée et le nombre de tâches en attente. Aucune information sur le contenu des tâches.

## Désactiver cette option

Dans **Paramètres**, **Sécurité**, désactivez **Envoyer des rapports d’erreur**. Aucune autre donnée n’est enregistrée ni envoyée, et les éléments en attente sont supprimés. Les erreurs restent visibles sur votre Machine, qui peut vous proposer une solution.

Voir [Sécurité et confidentialité](security-and-privacy.md).
