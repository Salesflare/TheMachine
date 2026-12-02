---
title: Notifications
area: settings
summary: Ce qui vous parvient, où et quand : seules les choses qui ne peuvent pas attendre vous font signe. Le reste se retrouve dans un récap matinal.
covers: settings:notify
code: notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: fd48d09a53f28be6
---
Moins de notifications, ou des notifications différentes ? Dans **Paramètres**, puis **Notifications**, choisissez où recevoir chaque type de notification :

- **Nouvelles tâches** : uniquement ce qui ne peut pas attendre, par exemple une tâche à échéance aujourd’hui ou urgente.
- **Résultats et questions** : une réponse prête à envoyer, une tâche qui nécessite une connexion, une question de Fleet.
- **Rappels** : les tâches mises en attente et les réponses que vous attendez, lorsqu’elles reviennent.
- **Récap du matin** : un bref récap de votre journée. Voir ci-dessous.
- **Récap du soir** : ce qui a été fait aujourd’hui et ce qui reste à faire demain. Voir ci-dessous.

Chaque type dispose d’un interrupteur pour **Téléphone** (l’application mobile ou les notifications dans le navigateur d’un téléphone), **Ordinateur** (l’application pour ordinateur ou les notifications dans le navigateur d’un ordinateur), **Telegram** une fois configuré et **E-mail** sur une Machine hébergée ou une Machine sur The Machine Network. Tout est activé, sauf les récapitulatifs sur Telegram. Les réglages Téléphone et Ordinateur reprennent l’état de votre ancien interrupteur **Push**.

Une colonne sans appareil indique **Aucun pour l’instant**. Ses interrupteurs ne fonctionnent que lorsqu’un appareil y a activé les notifications. Sous le tableau, chaque appareil est indiqué comme téléphone ou ordinateur.

Vos **Heures de travail** se trouvent dans le même onglet : jours travaillés, plages d’envoi des notifications, heure de retour des tâches mises en attente, heures des récapitulatifs et fuseau horaire. Voir [Heures de travail](work-hours.md).

## Uniquement ce qui ne peut pas attendre

Une notification push, un signal Telegram ou un e-mail est envoyé uniquement pour :

- une tâche à échéance aujourd’hui ou marquée comme urgente ;
- une réponse attendue par quelqu’un, rédigée et prête à envoyer ;
- une tâche pour laquelle vous devez vous connecter ;
- une tâche mise en attente qui revient à l’heure choisie.

Tout le reste apparaît discrètement sur le tableau de bord (et sans son sur Telegram) et attend le récap du matin. Les jours de congé, seules les tâches urgentes ou à échéance aujourd’hui vous font signe. Vous recevez au maximum 8 notifications push par jour. Après 3 jours sans ouvrir le tableau de bord, vous ne recevez que le récap du matin, jusqu’à votre retour.

## Quand les notifications sont envoyées

The Machine vérifie si vous utilisez réellement le tableau de bord, et pas seulement s’il est ouvert :

- En cours d’utilisation (au premier plan, avec un clic, une saisie ou un défilement au cours des 10 dernières minutes) : aucune notification ne vous fait signe. Les notifications Telegram sont silencieuses. Le simple fait d’ouvrir ou de recharger le tableau de bord ne compte pas.
- Absente (en arrière-plan, fermée ou inactive depuis 10 minutes) : une notification push est envoyée une minute après votre départ, sauf si vous êtes revenue et l’avez vue. Elle est envoyée sur vos téléphones, vos ordinateurs ou les deux, selon la ligne de ce type de notification.
- Vous n’avez rien reçu 15 minutes plus tard et la notification ne peut pas attendre : un e-mail est envoyé, au maximum un par heure. Les éléments que vous avez vus ou traités sont exclus. Chaque tâche n’y figure qu’une fois, dans son état actuel. La plupart du temps, le récap du matin est le seul e-mail envoyé.
- Une notification est considérée comme reçue lorsqu’elle s’affiche sur votre téléphone ou dans votre navigateur, ou lorsque Telegram reçoit le message. Un téléphone éteint, hors ligne ou dont les notifications sont désactivées ne compte pas. Il en va de même pour Telegram lorsque le tableau de bord est utilisé. Si la notification ne s’est affichée que sur un ordinateur, les tâches urgentes ou à échéance aujourd’hui sont quand même envoyées par e-mail : vous pourriez être absente.
- Vous n’avez pas l’application mobile, les notifications du navigateur ou Telegram ? L’e-mail est envoyé pour tous les éléments ci-dessus.
- Telegram est inaccessible : la notification push est quand même envoyée, une seule fois, et The Machine réessaie automatiquement d’envoyer le message sur Telegram.
- Une collègue vous confie une tâche et votre Machine ne peut pas vous joindre par téléphone ou sur Telegram : un e-mail contenant son titre et un lien est envoyé 15 minutes plus tard si vous ne l’avez toujours pas vue. Désactivez **E-mail** pour **Résultats et questions** pour désactiver cette notification.
- Votre connexion Claude expire dans les 3 jours ou a expiré : un e-mail contenant **Se reconnecter** est envoyé une seule fois par connexion. Désactivez **E-mail** pour **Résultats et questions** pour désactiver cette notification.
- En dehors de vos heures de travail : rien n’est envoyé. Le récap du matin vous informera.
- Une nouvelle tâche professionnelle créée un jour de congé attend l’heure du récap de votre prochain jour travaillé. La tâche indique quand elle vous parviendra, par exemple « Notification lun. 2 nov. · 08:30 ».

Les progrès et les modifications ne déclenchent jamais de notification. Un nouveau résultat sur une tâche que vous n’avez pas encore vue la met à jour sans envoyer de nouvelle notification. Plusieurs notifications rapprochées n’en déclenchent qu’une. L’icône de l’application indique le nombre de tâches qui nécessitent votre attention.

## Boutons des notifications

Chaque notification propose des boutons pour passer à l’étape suivante. Dans l’application mobile :

- Nouvelle tâche : **Faire**, **Mettre en attente**, **Marquer comme fait**.
- Brouillon prêt : **Ouvrir le brouillon**, **Mettre en attente**, **Marquer comme fait**.
- Résultat prêt : **Ouvrir**, **Marquer comme fait**, **Mettre en attente**.
- Réponse attendue, tâche bloquée ou connexion nécessaire : **Répondre**, **Ouvrir** ou **Se connecter**, puis **Mettre en attente** et **Marquer comme fait**.
- Rappel : **Marquer comme fait**, **Mettre en attente**, **Ouvrir**.
- Récap du matin : appuyez dessus pour l’ouvrir.

Le navigateur et Telegram n’en affichent que deux. Pour les questions de Fleet, les boutons **Répondre** et **Refuser** restent disponibles.

Aucune notification ne permet d’envoyer, de payer ou de soumettre quoi que ce soit. Un brouillon s’ouvre toujours avant l’envoi, pour que vous puissiez le voir. **Ouvrir le brouillon** affiche la tâche dans votre liste avec son brouillon complet. **Faire** lance le travail uniquement pour une nouvelle tâche.

Dans l’application mobile, vous devez d’abord déverrouiller l’appareil pour utiliser **Mettre en attente** ou **Marquer comme fait**. Dans un navigateur, le tableau de bord s’ouvre pour effectuer l’action et afficher **Annuler**. **Mettre en attente** fait revenir la tâche dans deux heures, ou le lendemain matin s’il s’agit d’un rappel.

Les e-mails contiennent des liens **Ouvrir** (et **Mettre en attente** pour les éléments en attente). Ils ouvrent uniquement le tableau de bord.

Si vous appuyez sur une notification, ou sur **Ouvrir** dans un e-mail ou sur Telegram, la tâche s’affiche dans votre liste, mise en évidence, où qu’elle se trouve alors : **Tout juste fait**, **Fait**, **Revient plus tard** ou dans une autre vue. Le chat ne s’ouvre jamais. Si la page n’était pas encore à jour, elle suit la tâche dès qu’elle le devient.

## Le récap du matin

Il est envoyé les jours travaillés à l’heure définie pour **Récap du matin**, sauf s’il n’y a rien à signaler. Si cette heure est antérieure à **Les mises en attente reviennent à**, le récap attend 5 minutes après cette heure pour inclure les tâches qui reviennent ce matin-là. **Aperçu** affiche le récap sans l’envoyer. Par défaut, il est envoyé par notification push et par e-mail, dans un format assez court pour être lu en un coup d’œil :

- un message d’accueil qui résume l’essentiel de la journée, par exemple « Bonjour Sam, 2 réponses sont prêtes à envoyer » ou, pour une seule tâche, « Bonjour Sam, prête à recevoir votre accord : envoyer le bon de commande ». Seules les tâches avec un brouillon ou un résultat à approuver sont considérées comme prêtes. Une tâche qui attend d’abord votre réponse ne l’est pas ;
- les tâches mentionnées dans le message d’accueil, chacune accompagnée d’un lien **Ouvrir**, ainsi que celles à échéance aujourd’hui ; sinon, jusqu’à trois choses à faire ;
- jusqu’à cinq tâches que vous avez ajoutées vous-même et qui attendent votre intervention, qu’elles soient ou non mentionnées dans le message d’accueil ;
- le nombre d’autres tâches qui peuvent attendre et le temps qu’il vous faudra pour les traiter à votre rythme, par exemple « 12 autres peuvent attendre, environ 5 min pour tout régler ». Les tâches qui attendent votre réponse ne sont pas incluses dans cette durée. Une tâche à échéance aujourd’hui, mais mise en attente jusqu’à plus tard, ou sur laquelle The Machine travaille encore, n’est pas comptée avant qu’elle attende votre intervention. Le nombre correspond aux tâches en attente dans votre liste ;
- vos réunions, résumées sur une ligne.

**Ouvrir** affiche la tâche dans votre liste, mise en évidence, même si elle est terminée ou mise en attente. Une promesse ouvre la tâche correspondante ou, si elle n’en a pas encore, sa propre page.

La notification push reprend le même contenu, sans les liens. Appuyez dessus ou sur le lien à la fin de l’e-mail pour relire ce récap dans **Tâches**.

## Le récap du soir

Il est envoyé une fois les jours travaillés, à l’heure définie dans **Heures de travail**, par défaut 15 minutes avant **Jusqu’à**, selon les modes choisis sur la ligne correspondante ci-dessus. Il est envoyé uniquement les jours où vous avez été présente : vous avez utilisé le tableau de bord ou fait un choix concernant une tâche dans le tableau de bord, sur Telegram, dans le chat ou à la voix. Aucun récap n’est envoyé les jours où aucune tâche n’a été terminée et aucune réunion n’a eu lieu.

Il commence par un bilan de la journée, par exemple « Bonsoir Sam, 4 tâches terminées aujourd’hui », puis présente une partie **Travail** et une partie **Perso**. Les parties vides sont omises. Une alerte concernant votre Machine n’apparaît dans aucune des deux parties. Elles contiennent chacune :

- **Fait aujourd’hui** : jusqu’à trois tâches terminées par vous ou votre Machine, puis « +12 autres » et les réunions de la journée, par exemple « +3 réunions : appel sur les tarifs et 2 autres » ;
- **À faire demain** (ou le prochain jour travaillé si nous sommes vendredi) : les premières réunions et les tâches à échéance.

Le récap se termine par le nombre de tâches qui nécessitent encore votre attention. Appuyez sur la notification push ou sur le lien à la fin de l’e-mail pour le relire, avec **Copier Travail** et **Copier Perso**. Pour ne plus le recevoir, désactivez sa ligne.

## Confidentialité

La notification push est envoyée directement de votre Machine à votre appareil et chiffrée pour celui-ci. Les e-mails transitent par le serveur de messagerie de The Machine et votre fournisseur de messagerie. Lorsque [Mode prudent](security-levels.md) masque le texte des tâches dans les notifications, les e-mails n’affichent que des nombres. Désactivez **E-mail** pour un type de notification pour qu’il ne soit plus envoyé par e-mail.

Activez les notifications push pour un appareil dans **Cet appareil**, ou consultez [Installer l’application](phone-app.md). L’[application mobile](mobile-app.md) envoie d’abord une ligne de texte via Apple ou Google, puis demande le titre et l’étape suivante à votre Machine.
