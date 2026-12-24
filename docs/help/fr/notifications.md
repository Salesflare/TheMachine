---
title: Notifications
area: settings
summary: Ce qui vous parvient, où et quand : seules les notifications urgentes vous dérangent, le reste arrive dans un récapitulatif matinal.
covers: settings:notify
code: machine/notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: 981a8611f5e02b17
---
Vous souhaitez recevoir moins de notifications ou en recevoir d’autres ? Dans **Paramètres**, puis **Notifications**, choisissez où recevoir chaque type de notification :

- **Nouvelles tâches** : uniquement celles qui ne peuvent pas attendre, par exemple une tâche à échéance aujourd’hui ou urgente.
- **Résultats et questions** : une réponse prête à envoyer, une tâche qui nécessite une connexion ou une question de Fleet.
- **Rappels** : les tâches mises en attente et les réponses que vous attendez, lorsqu’elles reviennent.
- **Récap du matin** : un bref récapitulatif de votre journée. Voir ci-dessous.
- **Récap du soir** : ce qui a été fait aujourd’hui et ce qui reste à faire demain. Voir ci-dessous.

Chaque type dispose d’un interrupteur pour **Téléphone** (l’application mobile ou les notifications dans le navigateur de votre téléphone), **Ordinateur** (l’application pour ordinateur ou les notifications dans le navigateur de votre ordinateur), **Telegram** une fois configuré, et **E-mail** sur une Machine hébergée ou sur une Machine du The Machine Network. Tout est activé, sauf les récaps sur Telegram. Par défaut, **Téléphone** et **Ordinateur** reprennent le réglage de votre ancien interrupteur **Push**.

Une colonne sans appareil affiche **Aucun pour l’instant**. Ses interrupteurs restent inactifs jusqu’à ce qu’un appareil reçoive des notifications. Sous le tableau, chaque appareil est indiqué comme téléphone ou ordinateur.

Vos **Heures de travail** se trouvent dans le même onglet : les jours travaillés, les heures auxquelles les notifications peuvent être envoyées, celles auxquelles les mises en attente reviennent, les heures des récaps et votre fuseau horaire. Consultez [Heures de travail](work-hours.md).

## Uniquement ce qui ne peut pas attendre

Une notification Push, un signal Telegram ou un e-mail est envoyé uniquement pour :

- une tâche à échéance aujourd’hui ou marquée comme urgente ;
- une réponse attendue, rédigée et prête à envoyer ;
- une tâche pour laquelle vous devez vous connecter ;
- une mise en attente qui revient à l’heure choisie.

Tout le reste apparaît discrètement sur le tableau de bord (et sans son sur Telegram) et attend le récapitulatif du matin. Un jour de congé, seules les tâches urgentes ou à échéance aujourd’hui vous dérangent. Vous recevez au maximum 8 notifications Push par jour. Si vous n’ouvrez pas le tableau de bord pendant 3 jours, vous ne recevez que le récapitulatif du matin jusqu’à votre retour.

## Quand les notifications sont envoyées

The Machine vérifie si vous utilisez vraiment le tableau de bord, et pas seulement s’il est ouvert :

- Vous l’utilisez (il est au premier plan et vous avez cliqué, saisi du texte ou fait défiler la page au cours des 10 dernières minutes) : aucune notification ne vous dérange. Les messages Telegram arrivent sans son. Le simple fait d’ouvrir ou d’actualiser le tableau de bord ne compte pas.
- Vous êtes absent·e (le tableau de bord est en arrière-plan, fermé ou inactif depuis 10 minutes) : une notification Push est envoyée une minute après votre départ, sauf si vous êtes revenu·e et l’avez vue. Elle est envoyée sur vos téléphones, vos ordinateurs ou les deux, selon la ligne correspondante.
- Vous n’avez rien reçu au bout de 15 minutes et la notification ne peut pas attendre : un e-mail est envoyé, au maximum un par heure. Les éléments que vous avez vus ou traités sont exclus, et chaque tâche n’y figure qu’une fois, dans son état actuel. La plupart du temps, le récapitulatif du matin est le seul e-mail.
- Une notification est considérée comme reçue si elle s’est affichée sur votre téléphone ou dans votre navigateur, ou si Telegram a accepté le message. Un téléphone éteint, hors ligne ou dont les notifications sont désactivées ne compte pas. Telegram ne compte pas non plus lorsque le tableau de bord est utilisé. Si la notification s’est affichée uniquement sur un ordinateur, les éléments urgents ou à échéance aujourd’hui sont tout de même envoyés par e-mail : vous êtes peut-être absent·e.
- Vous n’avez pas d’application mobile, de notifications dans votre navigateur ni de Telegram ? L’e-mail est envoyé pour tous les cas ci-dessus.
- Telegram est inaccessible : la notification Push est tout de même envoyée, une seule fois, et The Machine réessaie d’envoyer le message sur Telegram automatiquement.
- Un collègue vous confie une tâche et votre Machine ne peut pas vous joindre par téléphone ou sur Telegram : un e-mail contenant son titre et un lien est envoyé au bout de 15 minutes si vous ne l’avez toujours pas vue. Désactivez **E-mail** pour **Résultats et questions** pour ne plus en recevoir.
- Votre session auprès d’une IA prend fin : une seule notification est envoyée pendant vos heures de travail, sur les canaux choisis pour **Résultats et questions**. La notification Push indique ce qui est mis en pause. Si votre Machine dispose d’une page de configuration ou d’un lien vers le tableau de bord, l’e-mail contient un bouton **Se reconnecter**. Si la date de fin de votre session Claude est connue, l’e-mail peut être envoyé jusqu’à 3 jours à l’avance.
- En dehors de vos heures de travail : aucune notification. L’information figure dans le récap du matin.
- Une nouvelle tâche professionnelle un jour de congé attend l’heure du récap de votre prochain jour travaillé. La tâche indique quand vous la recevrez, par exemple : Notification lun. 2 nov. · 08:30.

Les progrès et les modifications ne déclenchent jamais de notification. Un nouveau résultat concernant une tâche que vous n’avez pas encore vue met à jour celle-ci sans envoyer de nouvelle notification. Plusieurs notifications rapprochées n’en déclenchent qu’une. L’icône de l’application indique le nombre de tâches qui nécessitent votre attention.

## Boutons des notifications

Chaque notification propose des boutons pour passer à l’étape suivante. Dans l’application mobile :

- Nouvelle tâche : **Faire**, **Mettre en attente**, **Marquer comme fait**.
- Brouillon prêt : **Ouvrir le brouillon**, **Mettre en attente**, **Marquer comme fait**.
- Résultat prêt : **Ouvrir**, **Marquer comme fait**, **Mettre en attente**.
- Une réponse est nécessaire, une tâche est bloquée ou une connexion est requise : **Répondre**, **Ouvrir** ou **Se connecter**, puis **Mettre en attente** et **Marquer comme fait**.
- Rappel : **Marquer comme fait**, **Mettre en attente**, **Ouvrir**.
- Une personne n’a toujours pas répondu : **Rédiger une relance**, **Mettre en attente**, **Marquer comme fait**. Sur iPhone, le premier bouton indique **Faire**.
- Récap du matin : touchez la notification pour l’ouvrir.

Un navigateur et Telegram en affichent deux. Pour les questions Fleet, le bouton **Répondre** reste disponible, ainsi que **Refuser**.

Aucun contenu n’est envoyé, payé ou soumis depuis une notification. Un brouillon s’ouvre toujours en premier pour que vous puissiez le vérifier avant son envoi. **Ouvrir le brouillon** affiche la tâche dans votre liste avec son brouillon complet. **Faire** lance uniquement le travail sur une nouvelle tâche, et **Rédiger une relance** ne fait que préparer le message.

Dans l’application mobile, les boutons **Mettre en attente** et **Marquer comme fait** vous demandent d’abord de déverrouiller l’appareil. Dans un navigateur, ces boutons ouvrent le tableau de bord, qui effectue l’action. Une tâche mise en attente revient au bout de deux heures, ou le lendemain matin s’il s’agit d’un rappel.

Les e-mails contiennent des liens **Ouvrir** (et **Mettre en attente** pour les éléments en attente). Ils ouvrent uniquement le tableau de bord.

Si vous touchez une notification, ou **Ouvrir** dans un e-mail ou sur Telegram, la tâche s’affiche dans votre liste et est mise en évidence, où qu’elle se trouve maintenant : **Tout juste fait**, **Fait**, **Revient plus tard** ou une autre vue. Le chat ne s’ouvre jamais. Si la page n’est pas encore à jour, elle suit la tâche dès qu’elle l’est.

## Le récap du matin

Il est envoyé les jours travaillés, à l’heure définie pour **Récap du matin**, sauf s’il n’y a rien à signaler. Si cette heure précède **Les mises en attente reviennent à**, l’envoi attend 5 minutes après cette heure pour inclure les tâches qui reviennent ce matin-là. **Aperçu** vous permet de le consulter sans l’envoyer.

Si The Machine ne peut vous joindre sur aucun appareil, par exemple avant que votre ordinateur soit de nouveau en ligne, elle réessaie toutes les 5 minutes pendant 3 heures maximum, et uniquement pendant vos heures de travail. Le récap du soir fonctionne de la même manière.

Par défaut, il est envoyé sous forme de notification Push et d’e-mail, assez court pour être lu d’un coup d’œil :

- une salutation avec les informations importantes de la journée, par exemple « Bonjour Sam, 2 réponses sont prêtes à envoyer » ou, pour une seule tâche, « Bonjour Sam, en attente de votre accord : envoyer le formulaire de commande ». Seules les tâches avec un brouillon ou un résultat à approuver sont considérées comme prêtes. Une tâche qui nécessite d’abord votre réponse ne l’est pas ;
- les tâches mentionnées dans la salutation, chacune avec un lien **Ouvrir**, ainsi que les tâches à échéance aujourd’hui ; sinon, jusqu’à trois choses à faire ;
- jusqu’à cinq tâches que vous avez ajoutées vous-même et qui attendent votre intervention, quel que soit le nombre indiqué dans la salutation ;
- le nombre d’autres tâches en attente et le temps nécessaire pour les traiter à votre rythme, par exemple : « 12 autres peuvent attendre, environ 5 min pour tout régler. » Les tâches qui attendent votre réponse ne sont pas comptées dans ce temps. Une tâche à échéance aujourd’hui, mais mise en attente jusqu’à plus tard, ou sur laquelle The Machine travaille encore, n’est comptée que lorsqu’elle attend votre intervention. Le nombre correspond aux tâches en attente dans votre liste ;
- vos réunions, sur une seule ligne.

**Ouvrir** affiche la tâche dans votre liste et la met en évidence, même si elle est terminée ou en attente. Une promesse ouvre la tâche correspondante ou sa propre page si elle n’a pas encore de tâche.

La notification Push reprend le même contenu, sans liens. Touchez-la, ou utilisez le lien à la fin de l’e-mail, pour relire ce récap dans **Tâches**.

## Le récap du soir

Il est envoyé une fois les jours travaillés, à l’heure définie dans **Heures de travail**, 15 minutes avant **Jusqu’à** par défaut, selon les modes choisis dans la ligne correspondante ci-dessus. Il n’est envoyé que les jours où vous avez été présent·e : vous avez utilisé le tableau de bord ou fait un choix concernant une tâche, sur Telegram, dans le chat ou à la voix. Il n’y en a pas les jours où aucune tâche n’a été terminée et aucune réunion n’a eu lieu.

Il commence par un bilan chiffré de la journée, par exemple « Bonsoir Sam, 4 tâches faites aujourd’hui », puis une partie **Travail** et une partie **Perso**. Une partie vide n’apparaît pas. Les alertes concernant votre Machine elle-même ne figurent dans aucune des deux. Chaque partie contient :

- **Fait aujourd’hui** : jusqu’à trois tâches terminées par vous ou votre Machine, puis « +12 autres » et les réunions de la journée, par exemple « +3 réunions : appel sur les tarifs et 2 autres » ;
- **À faire demain** (ou le prochain jour travaillé, le vendredi) : les premières réunions et les tâches à échéance.

Le récap indique le nombre de tâches qui nécessitent encore votre attention. Touchez la notification Push ou le lien à la fin de l’e-mail pour le relire, avec **Copier Travail** et **Copier Perso**. Pour l’arrêter, désactivez la ligne correspondante.

## Confidentialité

Les notifications Push sont envoyées directement de votre Machine à votre appareil et chiffrées pour celui-ci. Les e-mails transitent par le serveur de messagerie de The Machine et par votre fournisseur de messagerie. Lorsque le mode [Prudent](security-levels.md) masque le texte des tâches dans les notifications, les e-mails n’indiquent que les nombres. Désactivez **E-mail** pour un type de notification pour qu’il ne soit plus envoyé par e-mail.

Activez les notifications Push d’un appareil dans **Cet appareil**, ou consultez [Installer l’application](phone-app.md). L’[application mobile](mobile-app.md) envoie une simple ligne via Apple ou Google, puis demande à votre Machine le titre et l’étape suivante.
