---
title: Les amis et le Network
area: fleet
summary: Ajoutez des amis par leur nom d’utilisateur exact, trouvez les personnes que vous connaissez qui ont une Machine et associez une Machine sur votre propre ordinateur.
covers: friends
code: machine/fleet/friends.py, machine/fleet/network.py, meet.py, machine/app/meet.py, dashboard.html
site: Pair a self-hosted Machine
order: 5
translated: 8690138bf0dcdb78
---
## Amis

Ajoutez une personne avec son nom d’utilisateur exact, dans l’onglet **Fleet**, sous Amis. Vos amis peuvent demander qui connaît quelqu’un, obtenir du contexte sur une réunion et des présentations par l’intermédiaire de connaissances, et voir quand vous êtes occupé (uniquement vos périodes occupées, jamais leur contenu). Les jours qu’un agenda ne permet pas de vérifier apparaissent comme inconnus, jamais comme libres. Vous pouvez supprimer ou bloquer un ami à tout moment.

## Trouver des personnes que vous connaissez

Dans **Fleet**, sous **Network** :

- « Vérifier lesquels de mes contacts ont une Machine » vous suggère des personnes que vous connaissez.
- « Permettre aux personnes qui ont mon adresse e-mail de me trouver » leur permet de vous trouver.

Les deux options sont activées par défaut et désactivées au niveau de sécurité Prudent. Vous pouvez désactiver l’une ou l’autre à tout moment. Votre choix est conservé. Les personnes peuvent vous trouver avec l’adresse e-mail associée à votre compte (toujours activée) et avec vos adresses connectées, chacune ayant son propre interrupteur sous **Trouvable par**. Les adresses partagées comme info@ restent désactivées jusqu’à ce que vous les activiez.

Les personnes que vous connaissez apparaissent immédiatement comme tâches lorsque vous activez cette option, puis au fur et à mesure qu’elles rejoignent le Network. Pour chacune, vous pouvez choisir **Ami** ou **Famille** (**Connecter** pour un collègue), **Pas maintenant** ou **Ne jamais suggérer** dans le menu ⋯. Une fois que vous êtes amis, la personne ne vous est plus suggérée. **Quitter le Network** vous en retire.

Les personnes trouvées portent la mention **A une Machine** dans votre liste de personnes. La recherche porte sur les adresses de vos messages et celles que vous avez ajoutées à une personne avec **Modifier**. Si quelqu’un s’est inscrit avec une autre adresse, ajoutez-la à sa fiche. Sur la page d’une personne trouvée, **Ajouter comme ami** envoie la même demande que Connecter (**Ajouter comme famille** se trouve dans le menu ⋯).

Pour une personne sans Machine, l’option **Inviter sur The Machine** ouvre l’e-mail qu’elle recevra dans **Envoyer cet e-mail ?**. C’est le même e-mail que pour n’importe quelle tâche, et vous pouvez le modifier. Rien n’est envoyé avant que vous choisissiez **Envoyer maintenant**. Si vous fermez la fenêtre, l’invitation reste en attente comme tâche. Si aucune boîte mail ne peut envoyer l’e-mail, choisissez **Copier** ou **Ouvrir dans votre messagerie**.

Les numéros de téléphone sont également pris en compte : ceux des personnes avec qui vous avez discuté sur WhatsApp ou que vous avez rencontrées, ainsi que ceux que vous avez ajoutés avec **Modifier**. Votre numéro WhatsApp associé et les numéros indiqués dans À propos de vous permettent de vous trouver, chacun avec son propre interrupteur sous **Trouvable par**. Un numéro ne permet de trouver quelqu’un que si cette personne vous a aussi recherché ou si vous êtes amis. Personne ne peut donc essayer des numéros pour voir qui a une Machine.

## Planifier avec d’autres Machines

Quand une personne qui a une Machine écrit « retrouvons-nous la semaine prochaine », votre Machine demande à la sienne vos disponibilités et trouve un créneau qui vous convient à tous les deux, pendant vos heures de travail. Vous recevez chacun une tâche, par exemple « Rencontrer Alex Example », avec l’heure indiquée en dessous. Choisissez **Réserver**, **Autre horaire** ou **Pas nécessaire**. L’invitation est envoyée uniquement après que vous avez tous les deux choisi Réserver.

Seules vos disponibilités, libres ou occupées, sont transmises. Elles sont chiffrées de bout en bout, pour une durée maximale de 14 jours et arrondies à 15 minutes. Les événements privés comptent comme occupés. Une Machine peut faire une demande uniquement si vous vous êtes écrit par e-mail dans les deux sens. Réglez cette option sous **Ce que d’autres Machines peuvent demander à la mienne** : **Libre/occupé pour planifier** ou **Désactivé**, puis définissez la durée de vos réunions, le temps tampon et vos horaires préférés. Chaque demande apparaît dans Activité, sous Agenda.

Un créneau est considéré comme libre uniquement si votre agenda l’indique. Votre Machine ne propose aucun créneau si aucun agenda n’est connecté, s’il n’a pas pu être consulté pendant une journée ou si la date est à plus de 30 jours. Les événements d’une journée entière comptent comme occupés si leur statut est Occupé. Les événements marqués comme Libres ne comptent jamais comme occupés. Un événement d’une journée entière ajouté par une tâche est Libre, sauf si vous êtes absent ou indisponible ces jours-là. Dans ce cas, il indique « occupé » avant que vous l’ajoutiez.

Si la personne n’a pas de Machine ou ne répond pas, le brouillon d’e-mail contient un lien qui lui permet de choisir l’un de vos créneaux libres. Son choix apparaît comme une tâche avec **Réserver**. Rien n’est réservé avant que vous choisissiez cette option.

Le lien affiche uniquement les créneaux libres, selon les mêmes règles, et ne révèle rien d’autre à votre sujet. Il expire une fois la réunion réservée ou après 14 jours. L’e-mail affiche « Choisir un horaire ». En bas de page, le message « La Machine d’Alex a trouvé ces horaires. Trouvez les vôtres. » apparaît avec votre prénom. Désactivez-le avec **Pied de page des liens de réservation**. Chaque lien et chaque choix apparaissent dans Activité.

## Une Machine sur votre propre ordinateur

Pour rejoindre le Network depuis une Machine que vous gérez vous-même :

1. Dans le tableau de bord de votre Machine, ouvrez **Paramètres**, puis cliquez sur **Rejoindre le Network**.
2. Sur la page qui s’ouvre, connectez-vous (ou créez votre compte), puis confirmez. Votre Machine se connecte automatiquement, sans redémarrage.

Si le Network ne reconnaît plus une Machine que vous avez déjà associée, ouvrez **Fleet**, puis cliquez sur **Associer à nouveau**. Connectez-vous et confirmez sur la page qui s’ouvre.

La méthode avec code fonctionne toujours : cliquez sur **Associer une Machine autohébergée** dans la page de votre compte sur app.themachine.computer, puis exécutez `assistant fleet-pair` avec le code sur votre ordinateur et redémarrez. Le code ne fonctionne qu’une fois, pendant 15 minutes.

Vous pouvez associer jusqu’à 5 Machines à un compte. Vous pouvez déconnecter chacune d’elles depuis cette page.
