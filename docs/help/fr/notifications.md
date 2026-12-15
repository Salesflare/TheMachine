---
title: Notifications
area: settings
summary: Ce qui vous parvient, où et quand : seules les notifications qui ne peuvent pas attendre vous alertent, le reste est regroupé dans un récapitulatif matinal.
covers: settings:notify
code: notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: dd1a06fd9ac02a0a
---
Vous voulez recevoir moins de notifications, ou d’autres notifications ? Dans **Paramètres**, puis **Notifications**, choisissez où recevoir chaque type :

- **Nouvelles tâches** : uniquement ce qui ne peut pas attendre, comme une tâche due aujourd’hui ou urgente.
- **Résultats et questions** : une réponse prête à envoyer, une connexion nécessaire pour une tâche ou une question Fleet.
- **Rappels** : les tâches mises en attente et les réponses que vous attendez, lorsqu’elles reviennent.
- **Récap du matin** : un bref résumé de votre journée. Voir ci-dessous.
- **Récap du soir** : ce qui a été fait aujourd’hui et ce qui reste à faire demain. Voir ci-dessous.

Chaque type a un interrupteur pour **Téléphone** (l’application mobile ou les notifications dans le navigateur du téléphone), **Ordinateur** (l’application pour ordinateur ou les notifications dans le navigateur de l’ordinateur), **Telegram** une fois configuré, et **E-mail** sur une Machine hébergée ou une Machine sur The Machine Network. Tout est activé, sauf les récaps sur Telegram. Par défaut, les réglages Téléphone et Ordinateur reprennent l’ancien réglage **Push**.

Une colonne sans appareil indique **Aucun pour l’instant**. Ses interrupteurs restent inactifs jusqu’à ce qu’un appareil reçoive des notifications. Sous le tableau, chaque appareil est identifié comme téléphone ou ordinateur.

Vos **Heures de travail** se trouvent dans le même onglet : jours travaillés, horaires d’envoi des notifications, heure de retour des mises en attente, horaires des récaps et fuseau horaire. Voir [Heures de travail](work-hours.md).

## Uniquement ce qui ne peut pas attendre

Une notification Push, une alerte Telegram ou un e-mail est envoyé uniquement pour :

- une tâche dont l’échéance est aujourd’hui ou qui est marquée comme urgente ;
- une réponse attendue, rédigée et prête à envoyer ;
- une tâche qui nécessite que vous vous connectiez ;
- une mise en attente qui revient à l’heure choisie.

Tout le reste apparaît discrètement sur le tableau de bord (et sans alerte sur Telegram) et attend le récap du matin. Un jour de congé, seules les tâches urgentes ou dues aujourd’hui déclenchent une alerte. Vous recevrez au maximum 8 notifications Push par jour. Si vous n’ouvrez pas le tableau de bord pendant 3 jours, seul le récap du matin vous est envoyé, jusqu’à votre retour.

## Quand les notifications sont envoyées

The Machine vérifie si vous utilisez réellement le tableau de bord, et pas seulement s’il est ouvert :

- En cours d’utilisation (au premier plan, avec un clic, une saisie ou un défilement au cours des 10 dernières minutes) : aucune alerte. Les messages Telegram arrivent sans alerte. Le simple fait d’ouvrir ou de recharger la page ne compte pas.
- Inactif (en arrière-plan, fermé ou sans activité depuis 10 minutes) : une notification Push est envoyée une minute après votre départ, sauf si vous êtes revenu et l’avez vue. Elle est envoyée sur votre téléphone, vos ordinateurs ou les deux, selon la ligne correspondante.
- Si vous n’avez rien reçu au bout de 15 minutes et que la notification ne peut pas attendre, un e-mail vous est envoyé, au maximum une fois par heure. Les éléments que vous avez vus ou traités sont exclus, et chaque tâche n’apparaît qu’une fois, dans son état actuel. La plupart du temps, le récap du matin est le seul e-mail envoyé.
- « Reçu » signifie qu’une notification s’est affichée sur votre téléphone ou dans votre navigateur, ou que Telegram a accepté le message. Un téléphone éteint, hors ligne ou dont les notifications sont désactivées ne compte pas. Telegram ne compte pas non plus lorsque le tableau de bord est utilisé. Si la notification s’est affichée uniquement sur un ordinateur, les éléments urgents ou dus aujourd’hui sont tout de même envoyés par e-mail : vous êtes peut-être absent.
- Vous n’avez pas l’application mobile, les notifications du navigateur ou Telegram ? L’e-mail est envoyé pour tous les éléments ci-dessus.
- Telegram est inaccessible : la notification Push est tout de même envoyée une fois, et The Machine réessaie automatiquement d’envoyer le message sur Telegram.
- Un collègue vous confie une tâche et votre Machine ne peut pas vous joindre par téléphone ou sur Telegram : un e-mail contenant son titre et un lien vous est envoyé au bout de 15 minutes si vous ne l’avez toujours pas vue. Désactivez **E-mail** pour **Résultats et questions** pour ne plus recevoir ces e-mails.
- Votre connexion à l’IA expire : un seul avis est envoyé pendant vos heures de travail, sur les canaux choisis pour **Résultats et questions**. La notification Push indique ce qui est mis en pause. Si votre Machine dispose d’une page de configuration ou d’un lien vers le tableau de bord, l’e-mail contient un bouton **Se reconnecter**. Si la date d’expiration de votre connexion Claude est connue, l’e-mail peut être envoyé jusqu’à 3 jours à l’avance.
- En dehors de vos heures de travail : aucune notification. Le récap du matin vous en informera.
- Une nouvelle tâche de travail reçue un jour de congé attend l’heure d’envoi du récap de votre prochain jour travaillé. La tâche indique quand vous la recevrez, par exemple : Notification lun. 2 nov. · 08:30.

Les mises à jour de progression et les modifications ne déclenchent jamais de notification. Un nouveau résultat sur une tâche que vous n’avez pas encore vue est ajouté sans nouvelle notification. Plusieurs alertes rapprochées n’en déclenchent qu’une. L’icône de l’application indique le nombre de tâches qui nécessitent votre attention.

## Boutons des notifications

Chaque notification propose des boutons pour passer à l’étape suivante. Dans l’application mobile :

- Nouvelle tâche : **Faire**, **Mettre en attente**, **Marquer comme fait**.
- Brouillon prêt : **Ouvrir le brouillon**, **Mettre en attente**, **Marquer comme fait**.
- Résultat prêt : **Ouvrir**, **Marquer comme fait**, **Mettre en attente**.
- Une réponse est nécessaire, une tâche est bloquée ou vous devez vous connecter : **Répondre**, **Ouvrir** ou **Se connecter**, puis **Mettre en attente** et **Marquer comme fait**.
- Rappel : **Marquer comme fait**, **Mettre en attente**, **Ouvrir**.
- Quelqu’un n’a toujours pas répondu : **Rédiger une relance**, **Mettre en attente**, **Marquer comme fait**. Sur iPhone, le premier bouton indique **Faire**.
- Récap du matin : touchez la notification pour l’ouvrir.

Un navigateur et Telegram n’en affichent que deux. Pour les questions Fleet, l’option **Répondre** est toujours disponible, ainsi que **Refuser**.

Aucun message n’est envoyé, aucun paiement n’est effectué et aucun formulaire n’est envoyé depuis une notification. Un brouillon s’ouvre toujours d’abord pour que vous puissiez le vérifier avant son envoi. **Ouvrir le brouillon** affiche la tâche dans votre liste avec le brouillon en entier. **Faire** lance le travail uniquement pour une nouvelle tâche, et **Rédiger une relance** ne fait que préparer le message.

Dans l’application mobile, **Mettre en attente** et **Marquer comme fait** vous demandent d’abord de déverrouiller l’application. Dans un navigateur, les boutons ouvrent le tableau de bord, qui effectue l’action. Une tâche mise en attente revient au bout de deux heures, ou le lendemain matin s’il s’agit d’un rappel.

Les e-mails contiennent des liens **Ouvrir** (et **Mettre en attente** pour les éléments en attente). Ils ouvrent uniquement le tableau de bord.

Si vous touchez une notification, ou le lien **Ouvrir** dans un e-mail ou sur Telegram, la tâche s’affiche en surbrillance dans votre liste, où qu’elle se trouve maintenant : **Tout juste fait**, **Fait**, **Revient plus tard** ou une autre vue. Le chat ne s’ouvre jamais. Si la page n’était pas encore à jour, elle affiche la tâche dès qu’elle le devient.

## Le récap du matin

Il est envoyé les jours travaillés à l’heure définie dans **Récap du matin**, sauf s’il n’y a rien à signaler. Si cet horaire précède celui de **Les mises en attente reviennent à**, le récap attend 5 minutes après cette heure pour inclure les tâches qui reviennent ce matin-là. **Aperçu** vous permet de le consulter sans l’envoyer. Par défaut, il est envoyé par notification Push et par e-mail. Il est assez court pour être lu en un coup d’œil :

- un message d’accueil qui résume les éléments importants de la journée, par exemple « Bonjour Sam, 2 réponses sont prêtes à envoyer » ou, pour une seule tâche, « Bonjour Sam, prêt pour votre approbation : envoyer le bon de commande ». Seules les tâches avec un brouillon ou un résultat à approuver sont considérées comme prêtes. Une tâche qui nécessite d’abord votre réponse ne l’est pas ;
- les tâches mentionnées dans le message d’accueil, chacune avec un lien **Ouvrir**, ainsi que les tâches dues aujourd’hui ; sinon, au maximum trois choses à faire ;
- jusqu’à cinq tâches que vous avez ajoutées et qui attendent votre intervention, quel que soit le nombre indiqué dans le message d’accueil ;
- le nombre d’autres tâches qui peuvent attendre, ainsi que le temps nécessaire à votre rythme, par exemple « 12 autres peuvent attendre, comptez environ 5 min pour les traiter ». Les tâches qui attendent votre réponse ne sont pas incluses dans cette durée. Une tâche due aujourd’hui mais mise en attente jusqu’à plus tard, ou sur laquelle The Machine travaille encore, n’est pas comptée tant qu’elle n’attend pas votre intervention. Le nombre correspond aux tâches en attente dans votre liste ;
- vos réunions, sur une seule ligne.

Le lien **Ouvrir** affiche la tâche en surbrillance dans votre liste, même si elle est terminée ou mise en attente. Une promesse ouvre la tâche correspondante, ou sa propre page si elle n’en a pas encore.

La notification Push reprend le même contenu, sans liens. Touchez-la, ou utilisez le lien à la fin de l’e-mail, pour consulter à nouveau ce récap dans **Tâches**.

## Le récap du soir

Il est envoyé une fois les jours travaillés, à l’heure définie dans **Heures de travail**. Par défaut, il est envoyé 15 minutes avant **Jusqu’à**, selon les canaux choisis dans la ligne correspondante ci-dessus. Il n’est envoyé que les jours où vous avez été là : vous avez utilisé le tableau de bord ou choisi quoi faire pour une tâche, sur Telegram, dans un chat ou par commande vocale. Si aucune tâche n’a été terminée et qu’aucune réunion n’a eu lieu, vous ne recevez rien.

Il commence par un bilan de la journée, par exemple « Bonsoir Sam, 4 tâches faites aujourd’hui », puis une section **Travail** et une section **Perso**. Les sections vides sont omises. Les alertes concernant votre Machine n’apparaissent dans aucune des deux. Chaque section contient :

- **Fait aujourd’hui** : jusqu’à trois tâches terminées par vous ou votre Machine, puis « +12 autres » et les réunions de la journée, par exemple « +3 réunions : appel sur les tarifs et 2 autres » ;
- **À faire demain** (ou le prochain jour travaillé si c’est vendredi) : les premières réunions et les échéances à venir.

Le récap indique enfin le nombre de tâches qui nécessitent encore votre attention. Touchez la notification Push ou le lien à la fin de l’e-mail pour le consulter à nouveau, avec les options **Copier Travail** et **Copier Perso**. Pour ne plus le recevoir, désactivez la ligne correspondante.

## Confidentialité

Les notifications Push sont envoyées directement de votre Machine à votre appareil, où elles sont chiffrées. Les e-mails passent par le serveur de messagerie de The Machine et par votre fournisseur de messagerie. Lorsque le mode [Prudent](security-levels.md) masque le texte des tâches dans les notifications, les e-mails n’indiquent que le nombre de tâches. Désactivez **E-mail** pour un type de notification pour qu’il ne soit plus envoyé par e-mail.

Activez les notifications Push pour un appareil dans **Cet appareil**, ou consultez [Installer l’application](phone-app.md). L’[application mobile](mobile-app.md) reçoit une ligne simple via Apple ou Google, puis demande à votre Machine le titre et l’étape suivante.
