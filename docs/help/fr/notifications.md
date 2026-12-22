---
title: Notifications
area: settings
summary: Choisissez ce qui vous est envoyé, où et quand. Seules les notifications urgentes vous interrompent, les autres sont regroupées dans un récapitulatif matinal.
covers: settings:notify
code: notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: 74dfa8bfec3d411e
---
Vous recevez trop de notifications, ou pas les bonnes ? Dans **Paramètres**, puis **Notifications**, choisissez où recevoir chaque type de notification :

- **Nouvelles tâches** : uniquement les tâches urgentes, par exemple celles à échéance aujourd’hui.
- **Résultats et questions** : une réponse prête à envoyer, une connexion nécessaire à une tâche ou une question Fleet.
- **Rappels** : les tâches mises en attente et les réponses que vous attendez.
- **Récap du matin** : un bref récapitulatif de votre journée. Voir ci-dessous.
- **Récap du soir** : ce qui a été fait aujourd’hui et ce qu’il reste à faire demain. Voir ci-dessous.

Chaque type dispose d’un interrupteur pour **Téléphone** (l’application mobile ou les notifications dans le navigateur de votre téléphone), **Ordinateur** (l’application pour ordinateur ou les notifications dans le navigateur de votre ordinateur), **Telegram** une fois configuré, et **E-mail** sur une Machine hébergée ou une Machine sur The Machine Network. Tout est activé, sauf les récaps sur Telegram. Les options Téléphone et Ordinateur reprennent la valeur de votre ancien interrupteur **Push**.

Une colonne sans appareil connecté affiche **Aucun pour l’instant**. Ses interrupteurs restent inactifs jusqu’à ce qu’un appareil reçoive des notifications. Sous le tableau, chaque appareil est indiqué comme téléphone ou ordinateur.

L’onglet **Heures de travail** contient aussi vos jours travaillés, les heures auxquelles les notifications peuvent être envoyées, l’heure de retour des tâches mises en attente, l’heure des récaps et votre fuseau horaire. Voir [Heures de travail](work-hours.md).

## Uniquement les notifications urgentes

Une notification push, un message Telegram ou un e-mail est envoyé uniquement pour :

- une tâche à échéance aujourd’hui ou marquée comme urgente ;
- une réponse que quelqu’un attend, rédigée et prête à envoyer ;
- une tâche qui nécessite que vous vous connectiez ;
- une tâche mise en attente qui revient à l’heure choisie.

Tout le reste apparaît discrètement sur le tableau de bord (et sans notification sur Telegram) et attend le récap du matin. Un jour de congé, seules les tâches urgentes ou à échéance aujourd’hui déclenchent une notification. Vous recevez au maximum 8 notifications push par jour. Si vous n’ouvrez pas le tableau de bord pendant 3 jours, vous ne recevez que le récap du matin jusqu’à votre retour.

## Quand les notifications sont envoyées

L’application vérifie si vous utilisez réellement le tableau de bord, pas seulement s’il est ouvert :

- Vous l’utilisez (il est au premier plan et vous avez cliqué, saisi du texte ou fait défiler la page au cours des 10 dernières minutes) : aucune notification ne vous interrompt. Les messages Telegram arrivent sans notification. Ouvrir ou actualiser le tableau de bord ne suffit pas.
- Vous êtes absent (le tableau de bord est en arrière-plan, fermé ou inactif depuis 10 minutes) : une notification push est envoyée une minute après votre départ, sauf si vous êtes revenu et l’avez vue. Elle est envoyée sur vos téléphones, vos ordinateurs ou les deux, selon la ligne correspondante.
- Vous n’avez rien reçu au bout de 15 minutes et la notification ne peut pas attendre : un e-mail vous est envoyé, au maximum un par heure. Les éléments que vous avez vus ou traités sont exclus. Chaque tâche y figure une seule fois, dans son état actuel. La plupart du temps, le récap du matin est le seul e-mail envoyé.
- Une notification est considérée comme reçue si elle s’est affichée sur votre téléphone ou dans votre navigateur, ou si Telegram a pris en charge le message. Un téléphone éteint, hors ligne ou dont les notifications sont désactivées ne compte pas. Il en va de même pour Telegram lorsque le tableau de bord est utilisé. Si la notification ne s’est affichée que sur un ordinateur, les tâches urgentes ou à échéance aujourd’hui sont tout de même envoyées par e-mail : vous êtes peut-être absent.
- Vous n’avez pas l’application mobile, les notifications du navigateur ou Telegram ? L’e-mail est envoyé pour tous les éléments ci-dessus.
- Telegram est injoignable : la notification push est tout de même envoyée, une seule fois, et l’application réessaie automatiquement sur Telegram.
- Un collègue vous attribue une tâche et votre Machine ne peut pas vous joindre par téléphone ou sur Telegram : un e-mail contenant le titre de la tâche et un lien vous est envoyé après 15 minutes si vous ne l’avez toujours pas vue. Désactivez **E-mail** pour **Résultats et questions** pour ne plus recevoir ces e-mails.
- Votre session de connexion à une IA expire : vous recevez une notification pendant vos heures de travail, sur les canaux choisis pour **Résultats et questions**. La notification push indique ce qui est mis en pause. Si votre Machine dispose d’une page de configuration ou d’un lien vers le tableau de bord, l’e-mail contient un bouton **Se reconnecter**. Si la date d’expiration de votre connexion à Claude est connue, l’e-mail peut être envoyé jusqu’à 3 jours à l’avance.
- En dehors de vos heures de travail : aucune notification. L’information figure dans le récap du matin.
- Une nouvelle tâche de travail créée un jour non travaillé attend l’heure du récap de votre prochain jour travaillé. La tâche indique quand la notification sera envoyée, par exemple : Notification lun. 2 nov. · 08:30.

Les progrès et les modifications ne déclenchent jamais de notification. Un nouveau résultat pour une tâche que vous n’avez pas encore vue la met à jour sans envoyer de nouvelle notification. Plusieurs notifications rapprochées sont regroupées en une seule. L’icône de l’application indique le nombre de tâches qui nécessitent votre attention.

## Boutons des notifications

Chaque notification propose des boutons pour passer à l’étape suivante. Dans l’application mobile :

- Nouvelle tâche : **Faire**, **Mettre en attente**, **Marquer comme fait**.
- Brouillon prêt : **Ouvrir le brouillon**, **Mettre en attente**, **Marquer comme fait**.
- Résultat prêt : **Ouvrir**, **Marquer comme fait**, **Mettre en attente**.
- Une réponse est nécessaire, une tâche est bloquée ou une connexion est requise : **Répondre**, **Ouvrir** ou **Se connecter**, puis **Mettre en attente** et **Marquer comme fait**.
- Rappel : **Marquer comme fait**, **Mettre en attente**, **Ouvrir**.
- Quelqu’un n’a toujours pas répondu : **Rédiger une relance**, **Mettre en attente**, **Marquer comme fait**. Sur iPhone, le premier bouton indique **Faire**.
- Récap du matin : appuyez dessus pour l’ouvrir.

Un navigateur et Telegram n’affichent que deux de ces boutons. Pour les questions Fleet, les boutons **Répondre une fois** et **Refuser** restent disponibles.

Aucune notification ne permet d’envoyer, de payer ou de soumettre quoi que ce soit. Un brouillon s’ouvre toujours d’abord pour que vous puissiez le consulter avant son envoi. **Ouvrir le brouillon** affiche la tâche dans votre liste, avec le brouillon complet. **Faire** lance uniquement le travail sur une nouvelle tâche, et **Rédiger une relance** ne fait que rédiger le message.

Dans l’application mobile, vous devez d’abord déverrouiller votre téléphone pour utiliser **Mettre en attente** ou **Marquer comme fait**. Dans un navigateur, les boutons ouvrent le tableau de bord, qui effectue l’action. Une tâche mise en attente revient au bout de deux heures, ou le lendemain matin s’il s’agit d’un rappel.

Les e-mails contiennent des liens **Ouvrir** (et **Mettre en attente** pour les éléments en attente). Ils ouvrent uniquement le tableau de bord.

Si vous appuyez sur une notification, ou sur **Ouvrir** dans un e-mail ou sur Telegram, la tâche s’affiche en surbrillance dans votre liste, où qu’elle se trouve : **Tout juste fait**, **Fait**, **Revient plus tard** ou dans une autre vue. Le chat ne s’ouvre jamais. Si la page n’était pas encore à jour, elle affiche la tâche dès qu’elle le devient.

## Le récap du matin

Il est envoyé les jours travaillés à l’heure définie pour **Récap du matin**, sauf s’il n’y a rien à signaler. Si cette heure précède celle de **Les mises en attente reviennent à**, le récap attend 5 minutes après cette dernière, pour inclure les tâches qui reviennent ce matin-là. **Aperçu** affiche le récap sans l’envoyer.

Si l’application ne peut vous joindre nulle part, par exemple si votre ordinateur n’est pas encore reconnecté, elle réessaie toutes les 5 minutes pendant 3 heures maximum, dans la limite de vos heures de travail. Le récap du soir fonctionne de la même manière.

Par défaut, il est envoyé par notification push et par e-mail. Il est assez court pour être lu d’un coup d’œil :

- un message d’accueil indiquant l’essentiel de la journée, par exemple « Bonjour Sam, 2 réponses sont prêtes à envoyer » ou, pour une seule tâche, « Bonjour Sam, en attente de votre accord : Envoyer le bon de commande ». Seules les tâches avec un brouillon ou un résultat à approuver sont considérées comme prêtes. Une tâche qui nécessite d’abord votre réponse ne l’est pas ;
- les tâches mentionnées dans le message d’accueil, chacune avec un lien **Ouvrir**, ainsi que celles à échéance aujourd’hui ; sinon, jusqu’à trois choses à faire ;
- jusqu’à cinq tâches que vous avez ajoutées vous-même et qui attendent votre intervention, quel que soit le nombre indiqué dans le message d’accueil ;
- le nombre d’autres tâches en attente et le temps nécessaire pour les traiter à votre rythme, par exemple « 12 autres tâches en attente, environ 5 min pour les traiter. » Le temps estimé ne tient pas compte des tâches qui attendent votre réponse. Une tâche à échéance aujourd’hui, mais mise en attente jusqu’à plus tard, ou sur laquelle The Machine travaille encore, n’est comptée que lorsqu’elle attend votre intervention. Le nombre correspond aux tâches en attente dans votre liste ;
- vos réunions, sur une seule ligne.

Le lien **Ouvrir** affiche la tâche en surbrillance dans votre liste, même si elle est terminée ou mise en attente. Une promesse ouvre la tâche correspondante, ou sa propre page si elle n’a pas encore de tâche.

La notification push reprend les mêmes informations sans les liens. Appuyez dessus, ou sur le lien à la fin de l’e-mail, pour relire ce récap dans **Tâches**.

## Le récap du soir

Il est envoyé une fois les jours travaillés, à l’heure définie dans **Heures de travail**, soit 15 minutes avant **Jusqu’à** par défaut, selon les canaux choisis sur sa ligne ci-dessus. Il est envoyé uniquement les jours où vous avez été présent : vous avez utilisé le tableau de bord ou choisi une action sur une tâche, sur Telegram, dans un chat ou à la voix. Il n’y a pas de récap les jours sans tâche terminée ni réunion tenue.

Il commence par un bilan de la journée, par exemple « Bonsoir Sam, 4 tâches terminées aujourd’hui », suivi d’une partie **Travail** et d’une partie **Perso**. Les parties vides sont omises. Les alertes concernant votre Machine ne figurent dans aucune des deux. Chaque partie contient :

- **Fait aujourd’hui** : jusqu’à trois tâches terminées par vous ou votre Machine, puis « +12 autres » et les réunions de la journée, par exemple « +3 réunions : Appel sur les tarifs et 2 autres » ;
- **À faire demain** (ou votre prochain jour travaillé si nous sommes vendredi) : les premières réunions et les tâches à échéance.

Le récap se termine par le nombre de tâches qui nécessitent encore votre intervention. Appuyez sur la notification push, ou sur le lien à la fin de l’e-mail, pour le relire et accéder à **Copier Travail** et **Copier Perso**. Pour ne plus le recevoir, désactivez sa ligne.

## Confidentialité

Les notifications push sont envoyées directement de votre Machine à votre appareil, où elles sont chiffrées. Les e-mails transitent par le serveur de messagerie de The Machine et votre fournisseur de messagerie. Lorsque [Mode prudent](security-levels.md) masque le texte des tâches dans les notifications, les e-mails n’affichent que leur nombre. Désactivez **E-mail** pour un type de notification pour ne plus le recevoir par e-mail.

Activez les notifications push pour un appareil dans **Cet appareil**, ou consultez [Installer l’application](phone-app.md). L’[application mobile](mobile-app.md) envoie une ligne de texte simple par Apple ou Google, puis demande à votre Machine le titre de la tâche et l’étape suivante.
