---
title: Notifications
area: settings
summary: Ce qui vous parvient, où et quand : seules les notifications qui ne peuvent pas attendre vous interrompent. Le reste arrive dans un récap matinal.
covers: settings:notify
code: notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: 265fe75dbec57f0d
---
Moins de notifications, ou d’autres notifications ? Dans **Paramètres**, puis **Notifications**, choisissez où recevoir chaque type :

- **Nouvelles tâches** : uniquement ce qui ne peut pas attendre, comme une tâche à échéance aujourd’hui ou urgente.
- **Résultats et questions** : une réponse prête à envoyer, une connexion requise pour une tâche ou une question sur Fleet.
- **Rappels** : les tâches mises en attente et les réponses que vous attendez, lorsqu’elles reviennent.
- **Récap du matin** : un bref résumé de votre journée. Voir ci-dessous.
- **Récap du soir** : ce qui a été fait aujourd’hui et ce qui reste à faire demain. Voir ci-dessous.

Chaque type dispose d’un bouton pour **Téléphone** (l’app mobile ou les notifications dans le navigateur de votre téléphone), **Ordinateur** (l’app pour ordinateur ou les notifications dans le navigateur de votre ordinateur), **Telegram** une fois configuré, et **E-mail** sur une Machine hébergée ou une Machine sur The Machine Network. Tout est activé, sauf les récaps sur Telegram. Les réglages Téléphone et Ordinateur reprennent l’état de votre ancien bouton **Push**.

Une colonne sans appareil indique **Aucun pour l’instant**. Ses boutons restent inactifs jusqu’à ce qu’un appareil reçoive des notifications. Sous le tableau, chaque appareil est identifié comme téléphone ou ordinateur.

Vos **Heures de travail** se trouvent dans le même onglet : jours travaillés, plages d’envoi des notifications, heure de retour des mises en attente, heures des récaps et fuseau horaire. Voir [Heures de travail](work-hours.md).

## Uniquement ce qui ne peut pas attendre

Une notification push, une alerte Telegram ou un e-mail est envoyé uniquement pour :

- une tâche à échéance aujourd’hui ou marquée comme urgente ;
- une réponse attendue, rédigée et prête à envoyer ;
- une tâche qui nécessite votre connexion ;
- une mise en attente qui revient à l’heure choisie.

Tout le reste arrive discrètement sur le tableau de bord, et sans alerte sur Telegram, puis attend le récap du matin. Un jour de congé, seules les tâches urgentes ou à échéance aujourd’hui déclenchent une alerte. Vous recevez au maximum 8 notifications push par jour. Si vous n’ouvrez pas le tableau de bord pendant 3 jours, vous ne recevez plus que le récap du matin, jusqu’à votre retour.

## Quand les notifications sont envoyées

The Machine vérifie si vous utilisez réellement le tableau de bord, et pas seulement s’il est ouvert :

- Vous l’utilisez (il est au premier plan et vous avez cliqué, saisi du texte ou fait défiler la page au cours des 10 dernières minutes) : aucune alerte. Telegram vous envoie un message sans alerte. Le simple fait d’ouvrir ou de recharger le tableau de bord ne compte pas.
- Vous êtes absent·e (le tableau de bord est en arrière-plan, fermé ou inactif depuis 10 minutes) : une notification push est envoyée une minute après votre départ, sauf si vous êtes revenu·e et l’avez vue. Elle est envoyée à vos téléphones, à vos ordinateurs ou aux deux, selon la ligne correspondante.
- Vous n’avez rien reçu 15 minutes plus tard, et ça ne peut pas attendre : un seul e-mail est envoyé, au maximum une fois par heure. Les éléments que vous avez vus ou traités sont exclus, et chaque tâche n’y apparaît qu’une fois, dans son état actuel. La plupart du temps, le récap du matin est votre seul e-mail.
- Une notification est considérée comme reçue si elle s’est affichée sur votre téléphone ou dans votre navigateur, ou si Telegram a accepté le message. Un téléphone éteint, hors ligne ou dont les notifications sont désactivées ne compte pas. Telegram ne compte pas non plus lorsque le tableau de bord est utilisé. Si une notification urgente ou à échéance aujourd’hui ne s’est affichée que sur un ordinateur, un e-mail est quand même envoyé : vous êtes peut-être absent·e.
- Vous n’avez pas d’app mobile, de notifications de navigateur ni Telegram ? Vous recevez un e-mail pour tous les cas ci-dessus.
- Telegram est injoignable : la notification push est quand même envoyée, une seule fois, et The Machine réessaie automatiquement sur Telegram.
- Un collègue vous confie une tâche et votre Machine ne peut pas vous joindre par téléphone ou sur Telegram : un e-mail avec son titre et un lien est envoyé 15 minutes plus tard si vous ne l’avez toujours pas vue. Désactivez **E-mail** pour **Résultats et questions** pour ne plus recevoir cet e-mail.
- Votre connexion à l’IA expire : vous recevez une notification pendant vos heures de travail, sur les canaux choisis pour **Résultats et questions**. La notification push indique ce qui sera mis en pause. Si votre Machine dispose d’une page de configuration ou d’un lien vers le tableau de bord, l’e-mail contient un bouton **Se reconnecter**. Si la date d’expiration de votre connexion Claude est connue, l’e-mail peut arriver jusqu’à 3 jours à l’avance.
- En dehors de vos heures de travail : aucune notification. Le récap du matin vous en informe.
- Une nouvelle tâche professionnelle ajoutée un jour de congé attend l’heure du récap de votre prochain jour travaillé. La tâche indique quand vous recevrez une notification, par exemple : Notification lun. 2 nov. · 08:30.

Les changements de progression et les modifications ne déclenchent jamais de notification. Un nouveau résultat sur une tâche que vous n’avez pas encore vue la met à jour sans envoyer de nouvelle notification. Plusieurs notifications rapprochées n’en déclenchent qu’une seule. L’icône de l’app indique le nombre de tâches qui nécessitent votre attention.

## Boutons des notifications

Chaque notification propose des boutons pour passer à l’étape suivante. Dans l’app mobile :

- Nouvelle tâche : **Faire**, **Mettre en attente**, **Marquer comme fait**.
- Brouillon prêt : **Ouvrir le brouillon**, **Mettre en attente**, **Marquer comme fait**.
- Résultat prêt : **Ouvrir**, **Marquer comme fait**, **Mettre en attente**.
- Une réponse est attendue, une tâche est bloquée ou une connexion est requise : **Répondre**, **Ouvrir** ou **Se connecter**, puis **Mettre en attente** et **Marquer comme fait**.
- Rappel : **Marquer comme fait**, **Mettre en attente**, **Ouvrir**.
- Récap du matin : touchez-le pour l’ouvrir.

Les notifications du navigateur et de Telegram affichent deux de ces boutons. Pour les questions de Fleet, les boutons **Répondre une fois** et **Refuser** restent disponibles.

Aucun envoi, paiement ou envoi de formulaire n’est effectué depuis une notification. Un brouillon s’ouvre toujours d’abord, pour que vous puissiez le voir avant son envoi. **Ouvrir le brouillon** affiche la tâche dans votre liste avec le brouillon complet. **Faire** démarre uniquement le travail sur une nouvelle tâche.

Dans l’app mobile, **Mettre en attente** et **Marquer comme fait** vous demandent d’abord de déverrouiller l’app. Dans un navigateur, ces boutons ouvrent le tableau de bord, qui effectue l’action et affiche **Annuler**. Une tâche mise en attente revient au bout de deux heures, ou le lendemain matin s’il s’agit d’un rappel.

Les e-mails contiennent des liens **Ouvrir** et, pour les éléments en attente, **Mettre en attente**. Ces liens ouvrent uniquement le tableau de bord.

Lorsque vous touchez une notification, ou **Ouvrir** dans un e-mail ou sur Telegram, la tâche s’affiche en surbrillance dans votre liste, où qu’elle se trouve maintenant : **Tout juste fait**, **Fait**, **Revient plus tard** ou une autre vue. Le chat ne s’ouvre jamais. Si la page n’était pas encore à jour, elle affiche la tâche dès qu’elle l’est.

## Le récap du matin

Il est envoyé les jours travaillés à l’heure définie pour **Récap du matin**, sauf s’il n’y a rien à signaler. Si cette heure précède **Les mises en attente reviennent à**, le récap attend 5 minutes après cette heure pour inclure les tâches qui reviennent ce matin-là. **Aperçu** l’affiche sans l’envoyer. Par défaut, il est envoyé par notification push et par e-mail, dans un format assez court pour être lu d’un coup d’œil :

- une salutation qui résume l’essentiel de la journée, comme « Bonjour Sam, 2 réponses sont prêtes à être envoyées » ou, pour une seule tâche, « Bonjour Sam, en attente de votre accord : Envoyer le bon de commande ». Seules les tâches dont le brouillon ou le résultat attend votre approbation sont considérées comme prêtes. Une tâche qui attend d’abord votre réponse ne l’est pas ;
- les tâches mentionnées dans la salutation, chacune avec un lien **Ouvrir**, ainsi que les tâches à échéance aujourd’hui. Sinon, le récap affiche au maximum trois choses à faire ;
- jusqu’à cinq tâches que vous avez ajoutées vous-même et qui attendent votre intervention, quel que soit le nombre indiqué dans la salutation ;
- le nombre de tâches supplémentaires qui peuvent attendre et le temps qu’elles vous prendront à votre rythme, par exemple : « 12 autres peuvent attendre, environ 5 min pour les traiter. » Les tâches qui attendent votre réponse ne sont pas incluses dans ce temps. Une tâche à échéance aujourd’hui mais mise en attente jusqu’à plus tard, ou sur laquelle The Machine travaille encore, n’est pas comptée tant qu’elle n’attend pas votre intervention. Le nombre correspond aux tâches qui attendent dans votre liste ;
- vos réunions, sur une seule ligne.

**Ouvrir** affiche la tâche en surbrillance dans votre liste, même si elle est terminée ou mise en attente. Une promesse ouvre sa tâche ou, si elle n’en a pas encore, sa propre page.

La notification push reprend le même contenu, sans liens. Touchez-la, ou le lien à la fin de l’e-mail, pour relire ce récap dans **Tâches**.

## Le récap du soir

Il est envoyé une fois les jours travaillés, à l’heure définie dans **Heures de travail**, 15 minutes avant **Jusqu’à** par défaut, selon les canaux choisis sur sa ligne ci-dessus. Il n’est envoyé que les jours où vous étiez présent·e : vous avez utilisé le tableau de bord ou fait un choix sur une tâche, sur Telegram, dans le chat ou à la voix. Aucun récap n’est envoyé un jour sans tâche terminée ni réunion tenue.

Il commence par un bilan chiffré de la journée, par exemple « Bonsoir Sam, 4 tâches terminées aujourd’hui », puis une partie **Travail** et une partie **Perso**. Les parties vides sont omises. Les alertes concernant votre Machine elle-même n’apparaissent dans aucune des deux parties. Chacune contient :

- **Fait aujourd’hui** : jusqu’à trois tâches terminées par vous ou votre Machine, puis « +12 autres » et les réunions de la journée, par exemple « +3 réunions : Appel sur les tarifs et 2 autres » ;
- **À faire demain** (ou le prochain jour travaillé, le vendredi) : les premières réunions et les tâches à échéance.

Le récap se termine par le nombre de tâches qui nécessitent encore votre attention. Touchez la notification push ou le lien à la fin de l’e-mail pour le relire et utiliser **Copier Travail** et **Copier Perso**. Pour ne plus le recevoir, désactivez sa ligne.

## Confidentialité

Les notifications push sont envoyées directement de votre Machine à votre appareil, où elles sont chiffrées. Les e-mails passent par le serveur de messagerie de The Machine et votre fournisseur de messagerie. Lorsque [Prudent](security-levels.md) masque le texte des tâches dans les notifications, les e-mails n’affichent que des nombres. Désactivez **E-mail** pour un type de notification pour l’exclure des e-mails.

Activez les notifications push pour un appareil dans **Cet appareil**, ou consultez [Installer l’app](phone-app.md). L’[app mobile](mobile-app.md) envoie une notification générique par l’intermédiaire d’Apple ou de Google, puis demande à votre Machine le titre et l’étape suivante.
