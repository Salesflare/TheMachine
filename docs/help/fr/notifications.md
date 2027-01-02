---
title: Notifications
area: settings
summary: Ce qui vous parvient, où et quand : seules les notifications qui ne peuvent pas attendre vous alertent. Le reste est regroupé dans un récap matinal.
covers: settings:notify
code: machine/notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: f07255d7a30493de
---
Vous voulez moins de notifications, ou en recevoir d’autres ? Dans **Paramètres**, puis **Notifications**, choisissez où recevoir chaque type de notification :

- **Nouvelles tâches** : uniquement celles qui ne peuvent pas attendre, comme une tâche à échéance aujourd’hui ou urgente.
- **Résultats et questions** : une réponse prête à envoyer, une tâche qui nécessite une connexion ou une question Fleet.
- **Rappels** : les tâches mises en attente et les réponses que vous attendez, lorsqu’elles reviennent.
- **Récap du matin** : un bref résumé de votre journée. Voir ci-dessous.
- **Récap du soir** : ce qui a été fait aujourd’hui et ce qui reste à faire demain. Voir ci-dessous.

Chaque type dispose d’un interrupteur pour **Téléphone** (l’application mobile ou les notifications dans le navigateur de votre téléphone), **Ordinateur** (l’application pour ordinateur ou les notifications dans le navigateur de votre ordinateur), **Telegram** une fois configuré, et **E-mail** sur une Machine hébergée ou une Machine du The Machine Network. Tout est activé, sauf les récaps sur Telegram. Les options Téléphone et Ordinateur reprennent l’état de votre ancien interrupteur **Push**.

Une colonne sans appareil indique **Aucun pour l’instant**. Ses interrupteurs restent inactifs jusqu’à ce qu’un appareil reçoive des notifications. Sous le tableau, chaque appareil est identifié comme un téléphone ou un ordinateur.

Vos **Heures de travail** se trouvent dans le même onglet : jours travaillés, plage d’envoi des notifications, heure de retour des tâches mises en attente, heures des récaps et fuseau horaire. Voir [Heures de travail](work-hours.md).

## Seules les notifications qui ne peuvent pas attendre

Une notification push, une alerte Telegram ou un e-mail est envoyé uniquement pour :

- une tâche à échéance aujourd’hui ou marquée comme urgente ;
- une réponse attendue par quelqu’un, rédigée et prête à envoyer ;
- une tâche qui nécessite que vous vous connectiez ;
- une tâche mise en attente qui revient à l’heure choisie.

La toute première tâche fait également l’objet d’une notification, une seule fois et sans son, lorsque votre Machine n’a rien trouvé lors de son premier passage.

Tout le reste apparaît discrètement sur le tableau de bord, et sans alerte sur Telegram, en attendant le récap du matin. Lors d’un jour de repos, seules les tâches urgentes ou à échéance aujourd’hui vous alertent. Vous recevez au maximum 8 notifications push par jour. Si vous n’ouvrez pas le tableau de bord pendant 3 jours, seul le récap du matin vous parvient jusqu’à votre retour.

## Quand les notifications sont envoyées

L’application vérifie si vous utilisez réellement le tableau de bord, et pas seulement s’il est ouvert :

- Si vous l’utilisez (il est au premier plan et vous avez cliqué, saisi du texte ou fait défiler la page au cours des 10 dernières minutes), aucune alerte ne retentit. Les messages Telegram arrivent sans alerte. Ouvrir ou actualiser le tableau de bord ne suffit pas.
- Si vous êtes absent (le tableau de bord est en arrière-plan, fermé ou inactif depuis 10 minutes), une notification push est envoyée une minute après votre départ, sauf si vous êtes revenu et l’avez vue. Elle est envoyée sur votre téléphone, votre ordinateur ou les deux, selon la ligne correspondant à ce type de notification.
- Si rien ne vous est parvenu au bout de 15 minutes et que la notification ne peut pas attendre, un e-mail vous est envoyé, au maximum une fois par heure. Les éléments que vous avez vus ou traités sont exclus. Chaque tâche n’apparaît qu’une fois, dans son état actuel. La plupart du temps, le récap du matin est le seul e-mail envoyé.
- Une notification est considérée comme reçue si elle s’est affichée sur votre téléphone ou dans votre navigateur, ou si Telegram a pris en charge le message. Un téléphone éteint, hors ligne ou dont les notifications sont désactivées ne compte pas. Telegram ne compte pas non plus lorsque vous utilisez le tableau de bord. Si la notification ne s’est affichée que sur un ordinateur, les éléments urgents ou à échéance aujourd’hui sont tout de même envoyés par e-mail : vous êtes peut-être absent.
- Vous n’avez pas l’application mobile, les notifications du navigateur ou Telegram ? Un e-mail est envoyé pour tous les éléments ci-dessus.
- Telegram est inaccessible : la notification push est tout de même envoyée, une seule fois, et une nouvelle tentative d’envoi à Telegram est effectuée automatiquement.
- Un collègue vous attribue une tâche et votre Machine ne peut pas vous joindre par téléphone ou sur Telegram : un e-mail contenant son titre et un lien vous est envoyé 15 minutes plus tard si vous ne l’avez toujours pas vue. Désactivez **E-mail** pour **Résultats et questions** pour ne plus recevoir ces e-mails.
- Votre connexion à l’IA expire : une notification est envoyée pendant vos heures de travail sur les canaux choisis pour **Résultats et questions**. La notification push indique ce qui est en pause. Si votre Machine dispose d’une page de configuration ou d’un lien vers le tableau de bord, l’e-mail contient un bouton **Se reconnecter**. Si la date d’expiration de votre connexion Claude est connue, l’e-mail peut être envoyé jusqu’à 3 jours à l’avance.
- Une source est en pause jusqu’à votre reconnexion, ou son accès a été révoqué : une notification est envoyée une heure plus tard sur les mêmes canaux, avec l’heure depuis laquelle aucune nouvelle donnée n’est arrivée. Un rappel est envoyé 3 jours plus tard. Voir [Connexions](connections.md).
- Une séquence LinkedIn s’arrête d’elle-même : une notification ouvre la tâche concernée, puis un rappel vous est envoyé trois jours ouvrés plus tard. Voir [LinkedIn](linkedin.md).
- Autre chose s’est arrêtée d’elle-même : des connexions LinkedIn ou des messages anciens non lus depuis plus de deux jours, une compétence apprise qui s’est désactivée, ou un téléphone ou un Mac qui recevait des messages et n’a plus rien reçu depuis trois jours. Une notification un jour travaillé, puis un rappel trois jours ouvrés plus tard.
- Une routine dont le dernier jour est passé apparaît sur une seule ligne dans le récap du matin suivant.

Si les notifications d’un téléphone s’arrêtent d’elles-mêmes, **Paramètres**, puis **Notifications**, indique depuis quand et comment les réactiver.
- En dehors de vos heures de travail : aucune notification. Le récap du matin en parle.
- Une nouvelle tâche Travail reçue un jour de repos attend l’heure du récap de votre prochain jour travaillé. La tâche indique quand elle vous sera envoyée, par exemple : Notification lun. 2 nov. · 08:30.

Les avancées et les modifications ne déclenchent jamais de notification. Si un nouveau résultat arrive pour une tâche que vous n’avez pas encore vue, il est ajouté sans nouvelle notification. Une série de notifications déclenche une seule alerte. L’icône de l’application indique le nombre de tâches qui nécessitent votre attention.

## Le robot lève la main

Cette fonctionnalité est en test et n’est pas encore disponible pour tout le monde. Quand une tâche que vous avez demandée est prête ou bloquée par une question, le robot sur ordinateur lève la main à la place d’une notification, sans son. À côté s’affichent le résultat ou la question. Il fait de même pour les tâches que vous n’avez pas demandées lorsqu’elles ne peuvent pas attendre.

Une tâche que vous avez demandée et qui peut attendre peut aussi faire lever la main au robot, mais uniquement pendant vos heures de travail. Une tâche qui n’a abouti à rien reste discrètement dans votre liste. Une tâche que vous avez ouverte de cette façon ne réapparaît pas dans le récap du matin suivant, sauf si elle arrive à échéance ce jour-là.

**Afficher** ouvre le [Chat](main-chat.md), où vous trouverez la réponse et la prochaine étape. **Plus tard** met la tâche en attente pendant deux heures. Si vous ne faites rien, le robot baisse la main et la tâche reste dans votre liste.

Cela se produit uniquement sur l’ordinateur que vous utilisez, pendant vos heures de travail, et jamais pendant une conversation vocale ou lorsque vous utilisez le tableau de bord. Si l’écran est verrouillé ou occupé par une autre fenêtre, si vous faites une présentation ou si l’application est fermée, le fonctionnement habituel s’applique. C’est aussi le cas pour une tâche dont le texte ne peut pas s’afficher dans les notifications.

Trois fois par jour au maximum. Ensuite, les notifications habituelles prennent le relais. Si vous ignorez trois alertes d’affilée, le robot cesse de lever la main pendant une semaine.

## Boutons des notifications

Chaque notification propose des boutons pour passer à l’étape suivante. Dans l’application mobile :

- Nouvelle tâche : Faire, Mettre en attente, Marquer comme fait.
- Brouillon prêt : Ouvrir le brouillon, Mettre en attente, Marquer comme fait.
- Résultat prêt : Ouvrir, Marquer comme fait, Mettre en attente.
- Une réponse est nécessaire, une tâche est bloquée ou une connexion est requise : Répondre, Ouvrir ou Se connecter, puis Mettre en attente et Marquer comme fait.
- Rappel : Marquer comme fait, Mettre en attente, Ouvrir.
- Quelqu’un n’a toujours pas répondu : Rédiger une relance, Mettre en attente, Marquer comme fait. Sur iPhone, le premier bouton indique Faire.
- Récap du matin : appuyez dessus pour l’ouvrir.

Dans un navigateur et sur Telegram, deux de ces boutons s’affichent. Pour les questions Fleet, les boutons Répondre et Refuser sont toujours présents.

Aucune notification ne permet d’envoyer, de payer ou de soumettre quoi que ce soit. Un brouillon s’ouvre toujours avant envoi pour que vous puissiez le consulter. Ouvrir le brouillon affiche la tâche dans votre liste avec le brouillon complet. Faire lance le travail uniquement pour une nouvelle tâche, et Rédiger une relance crée uniquement un brouillon.

Dans l’application mobile, vous devez déverrouiller votre téléphone avant d’utiliser Mettre en attente ou Marquer comme fait. Dans un navigateur, ces boutons ouvrent le tableau de bord, qui effectue l’action. Une tâche mise en attente revient au bout de deux heures, ou le lendemain matin s’il s’agit d’un rappel.

Les e-mails contiennent des liens Ouvrir, et Mettre en attente pour les éléments en attente. Ils ouvrent uniquement le tableau de bord.

Appuyer sur une notification ou sur **Ouvrir** dans un e-mail ou sur Telegram affiche la tâche dans votre liste, mise en évidence, où qu’elle se trouve : **Tout juste fait**, **Fait**, **Revient plus tard** ou une autre vue. Cela n’ouvre jamais le chat. Si la page n’était pas encore à jour, elle affiche la tâche dès qu’elle l’est. Une notification concernant autre chose ouvre l’élément correspondant : une page prête, une routine ou une connexion à rétablir.

## Le récap du matin

Il est envoyé les jours travaillés à l’heure définie pour **Récap du matin**, sauf s’il n’y a rien à signaler. Si cette heure précède celle de **Les mises en attente reviennent à**, il attend 5 minutes après cette dernière afin d’inclure les tâches qui reviennent ce matin-là. **Aperçu** permet de le consulter sans l’envoyer.

S’il ne parvient à vous joindre nulle part, par exemple parce que votre ordinateur n’est pas encore reconnecté, il réessaie toutes les 5 minutes, pendant 3 heures maximum et uniquement durant vos heures de travail. Le récap du soir fait de même.

Par défaut, le récap est envoyé par notification push et par e-mail. Il est assez court pour être lu d’un coup d’œil :

- un message d’accueil indiquant l’essentiel de la journée, par exemple « Bonjour Sam, 2 réponses sont prêtes à envoyer » ou, pour une seule tâche, « Bonjour Sam, en attente de votre accord : Envoyer le bon de commande ». Seules les tâches avec un brouillon ou un résultat à approuver sont considérées comme prêtes. Une tâche qui attend d’abord votre réponse ne l’est pas ;
- les tâches mentionnées dans le message d’accueil, chacune avec un lien Ouvrir, ainsi que celles à échéance aujourd’hui ; sinon, trois tâches au maximum ;
- jusqu’à cinq tâches que vous avez ajoutées vous-même et qui attendent votre intervention, quel que soit le nombre indiqué dans le message d’accueil ;
- le nombre de tâches supplémentaires qui peuvent attendre et le temps nécessaire pour les traiter à votre rythme, par exemple « 12 autres tâches peuvent attendre, environ 5 min pour les traiter ». Les tâches qui attendent votre réponse ne sont pas prises en compte dans ce temps. Une tâche à échéance aujourd’hui, mais mise en attente jusqu’à plus tard, ou sur laquelle The Machine travaille encore, n’est comptée que lorsqu’elle attend votre intervention. Le nombre correspond aux tâches en attente dans votre liste ;
- vos réunions, sur une seule ligne.

Ouvrir affiche la tâche dans votre liste, mise en évidence, même si elle est terminée ou mise en attente. Une promesse ouvre la tâche associée, ou sa propre page si elle n’en a pas encore.

La notification push reprend le même contenu, sans les liens. Appuyez dessus, ou sur le lien à la fin de l’e-mail, pour relire ce récap dans **Tâches**. Sur Telegram, il est précédé d’un salut et suivi d’une formule de clôture. Le bouton **Ouvrir** en dessous permet de faire de même.

### Sous forme de récit

Cette fonctionnalité est en test et n’est pas encore disponible pour tout le monde. Lorsque **Le rédiger sous forme d’histoire** est activé sous **Récap du matin**, dans **Paramètres** > **Notifications**, le récap que vous ouvrez dans **Tâches** commence par un court récit de votre journée : les une ou deux choses les plus importantes et pourquoi, ce qui a évolué depuis votre dernier jour travaillé et ce qui vous attend. Chaque élément mentionné est un lien.

La liste habituelle apparaît juste en dessous. Les notifications et les e-mails restent inchangés.

**Travail** et **Perso** ont chacun leur propre partie, composée uniquement de leurs éléments. Ainsi, **Copier Travail** ne contient jamais d’élément Perso. Lorsque le filtre **Travail** ou **Perso** est activé, vous ne voyez et ne copiez que la partie correspondante.

**Écouter** lit le récap à voix haute avec la voix de votre appareil, sans rien envoyer. **Arrêter** met fin à la lecture. Si votre appareil ne dispose pas d’une voix dans votre langue, le bouton ne s’affiche pas.

Votre Machine vérifie chaque phrase à partir des tâches et des réunions concernées, et supprime celles qui ne tiennent pas la route. S’il ne reste pas assez de contenu ou si le récit n’est pas prêt à temps, vous recevez le récap sans récit. C’est aussi le cas lorsqu’il n’y a qu’une seule chose à signaler, ou lorsque [Prudent](security-levels.md) ou **Texte dans les notifications** masque le texte des tâches.

## Le récap du soir

Il est envoyé une fois les jours travaillés, à l’heure définie dans **Heures de travail**, par défaut 15 minutes avant **Jusqu’à**, selon les canaux choisis dans la ligne ci-dessus. Il est envoyé uniquement les jours où vous étiez présent : vous avez utilisé le tableau de bord ou fait un choix concernant une tâche, sur Telegram, dans le chat ou à la voix. Il n’y en a pas les jours sans tâche terminée ni réunion tenue.

Il commence par un bilan chiffré de la journée, par exemple « Bonsoir Sam, 4 tâches terminées aujourd’hui », puis présente une section **Travail** et une section **Perso**. Les sections vides sont omises. Les alertes concernant votre Machine elle-même ne figurent dans aucune des deux sections. Chacune contient :

- **Fait aujourd’hui** : jusqu’à trois tâches terminées par vous ou votre Machine, puis « +12 autres » et les réunions de la journée, par exemple « +3 réunions : Appel sur les tarifs et 2 autres » ;
- **À faire demain** (ou le prochain jour travaillé, le vendredi) : les premières réunions et les éléments à échéance.

Il se termine par le nombre de tâches qui nécessitent encore votre attention. Appuyez sur la notification push, ou sur le lien à la fin de l’e-mail, pour le relire avec **Copier Travail** et **Copier Perso**. Pour arrêter de le recevoir, désactivez sa ligne.

## Confidentialité

Les notifications push sont envoyées directement de votre Machine à votre appareil, où elles sont chiffrées. Les e-mails transitent par le serveur de messagerie de The Machine et par votre fournisseur de messagerie. Lorsque [Prudent](security-levels.md) masque le texte des tâches dans les notifications, les e-mails n’indiquent que leur nombre. Désactivez **E-mail** pour un type de notification pour qu’il ne soit plus envoyé par e-mail.

Activez les notifications push d’un appareil dans **Cet appareil**, ou consultez [Installer l’application](phone-app.md). L’[application mobile](mobile-app.md) envoie une ligne de texte simple via Apple ou Google, puis demande à votre Machine le titre et l’étape suivante.
