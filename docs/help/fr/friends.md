---
title: Amis et Network
area: fleet
summary: Ajoutez des amis par nom d’utilisateur, trouvez les personnes que vous connaissez qui ont une Machine et associez une Machine sur votre propre ordinateur.
covers: friends
code: friends.py, machine/fleet/network.py, meet.py, meet_app.py, dashboard.html
site: Pair a self-hosted Machine
order: 5
translated: 4f82081fc7f80489
---
## Amis

Ajoutez quelqu’un avec son nom d’utilisateur exact, dans l’onglet **Fleet**, à la section Amis. Vos amis peuvent demander qui connaît quelqu’un, obtenir du contexte sur une réunion et être présentés par une connaissance. Ils peuvent aussi voir quand vous êtes occupé, uniquement les périodes où vous l’êtes, jamais la raison. Les jours dont l’agenda ne précise pas le statut apparaissent comme inconnus, jamais comme libres. Vous pouvez retirer ou bloquer un ami à tout moment.

## Trouver les personnes que vous connaissez

Dans **Fleet**, à la section **Network** :

- « Vérifier lesquels de mes contacts ont une Machine » suggère des personnes que vous connaissez.
- « Permettre aux personnes qui ont mon adresse e-mail de me trouver » leur permet de vous trouver.

Ces deux options sont activées par défaut et désactivées au niveau de sécurité Prudent. Vous pouvez désactiver l’une ou l’autre à tout moment. Votre choix est conservé. Les personnes peuvent vous trouver grâce à votre adresse e-mail de connexion, toujours activée, et à vos adresses associées, chacune avec son propre interrupteur sous **Trouvable par**. Les adresses partagées, comme info@, restent désactivées jusqu’à ce que vous les activiez.

Quand vous activez cette option, les personnes que vous connaissez apparaissent tout de suite sous forme de tâche, puis les autres apparaissent au fur et à mesure qu’elles rejoignent le réseau. Pour chacune, le menu ⋯ propose **Ami**, **Famille** (**Connecter** pour un collègue), **Pas maintenant** et **Ne jamais suggérer**. Une fois que vous êtes amis, la personne ne vous est plus suggérée. **Quitter le Network** vous en retire.

Les personnes trouvées affichent **A une Machine** dans votre liste de personnes. La recherche vérifie les adresses dans vos messages et celles que vous avez ajoutées à une personne avec **Modifier**. Si quelqu’un s’est inscrit avec une autre adresse, ajoutez-la à sa fiche. Sur la page d’une personne trouvée, **Ajouter comme ami** envoie la même demande que **Connecter**. **Ajouter comme famille** se trouve dans le menu ⋯.

Pour une personne qui n’a pas de Machine, l’option **Inviter sur The Machine** ouvre l’e-mail qu’elle recevra, sous **Envoyer cet e-mail ?**. C’est le même e-mail que pour les autres tâches, et vous pouvez le modifier. Rien n’est envoyé avant que vous appuyiez sur **Envoyer maintenant**. Si vous fermez la fenêtre, l’invitation reste en attente sous forme de tâche. Si aucune boîte mail ne peut envoyer de messages, choisissez **Copier** ou **Ouvrir dans votre messagerie**.

Les numéros de téléphone sont aussi pris en compte : ceux des conversations WhatsApp avec les personnes à qui vous avez écrit ou que vous avez rencontrées, et ceux que vous avez ajoutés avec **Modifier**. Votre numéro WhatsApp associé et les numéros indiqués dans la section À propos de vous permettent aussi de vous trouver. Chacun a son propre interrupteur sous **Trouvable par**. Un numéro ne permet de trouver quelqu’un que si cette personne a aussi recherché votre numéro, ou si vous êtes amis. Personne ne peut donc essayer des numéros pour savoir qui a une Machine.

## Planifier avec d’autres Machines

Quand une personne qui a une Machine écrit « retrouvons-nous la semaine prochaine », votre Machine demande à la sienne quels créneaux sont libres, puis en trouve un qui vous convient à tous les deux, pendant vos heures de travail. Vous recevez chacun une tâche, comme « Retrouver Alex Example », avec l’horaire en dessous. Appuyez sur **Réserver**, **Autre horaire** ou **Pas nécessaire**. L’invitation est envoyée uniquement quand vous avez tous les deux appuyé sur **Réserver**.

Seules les informations libre ou occupé sont transmises, chiffrées de bout en bout, pour une durée maximale de 14 jours et arrondies à 15 minutes. Les événements privés comptent comme des périodes occupées. Une Machine ne peut faire une demande que si vous vous êtes écrit par e-mail dans les deux sens. Configurez cette option sous **Ce que d’autres Machines peuvent demander à la mienne** : **Libre/occupé pour planifier** ou **Désactivé**, ainsi que la durée de vos réunions, les marges entre elles et vos horaires préférés. Chaque demande apparaît dans Activité, sous Agenda.

Un créneau est libre uniquement si votre agenda l’indique. Votre Machine ne propose aucun créneau si aucun agenda n’est associé, si elle n’a pas pu le consulter pendant une journée ou si le créneau est à plus de 30 jours. Les événements sur toute la journée comptent comme occupés quand ils sont marqués comme tels. Ceux marqués comme libres ne comptent jamais comme occupés. Un événement sur toute la journée ajouté par une tâche est marqué comme libre, sauf si vous êtes absent ou avez déjà prévu quelque chose ces jours-là. Dans ce cas, il est indiqué comme « occupé » avant que vous l’ajoutiez.

Si l’autre personne n’a pas de Machine ou ne répond pas, le brouillon d’e-mail contient un lien pour choisir l’un de vos créneaux libres. Son choix apparaît sous forme de tâche avec **Réserver**. Rien n’est réservé avant que vous appuyiez dessus.

Le lien affiche uniquement les créneaux libres, selon les mêmes règles, et ne révèle rien d’autre à votre sujet. Il expire dès que la réunion est réservée ou après 14 jours. Dans l’e-mail, il apparaît sous le nom « Choisir un horaire ». En bas de la page, le message indique « La Machine d’Alex a trouvé ces créneaux. Lancez la vôtre. », avec votre prénom. Désactivez ce message avec **Pied de page des liens de réservation**. Chaque lien et chaque choix apparaissent dans Activité.

## Une Machine sur votre propre ordinateur

Pour rejoindre le Network depuis une Machine que vous hébergez vous-même :

1. Dans le tableau de bord de votre Machine, ouvrez **Paramètres**, puis appuyez sur **Rejoindre le Network**.
2. Sur la page qui s’ouvre, connectez-vous ou créez votre compte, puis confirmez. Votre Machine se connecte automatiquement, sans redémarrage.

Si le Network ne reconnaît plus une Machine que vous avez déjà associée, ouvrez **Fleet** et appuyez sur **Associer à nouveau**. Connectez-vous et confirmez sur la page qui s’ouvre.

La méthode par code fonctionne toujours : appuyez sur **Associer une Machine hébergée par vos soins** sur la page de votre compte à l’adresse app.themachine.computer, puis exécutez `assistant fleet-pair` avec le code sur votre ordinateur et redémarrez. Le code ne fonctionne qu’une fois et expire au bout de 15 minutes.

Vous pouvez associer jusqu’à 5 Machines par compte. Vous pouvez déconnecter chacune d’elles depuis cette page.
