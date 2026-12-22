---
title: Amis et Network
area: fleet
summary: Ajoutez des amis avec leur nom d’utilisateur exact, trouvez les personnes que vous connaissez qui ont une Machine et associez une Machine sur votre propre ordinateur.
covers: friends
code: machine/fleet/friends.py, machine/fleet/network.py, meet.py, meet_app.py, dashboard.html
site: Pair a self-hosted Machine
order: 5
translated: d4161294fb86b9e7
---
## Amis

Ajoutez une personne avec son nom d’utilisateur exact dans l’onglet **Fleet**, sous Amis. Vos amis peuvent demander qui connaît quelqu’un, obtenir du contexte sur une réunion et des mises en relation, et voir quand vous êtes occupé (uniquement vos périodes d’indisponibilité, jamais leur motif). Les jours pour lesquels l’agenda ne donne aucune information apparaissent comme inconnus, jamais comme libres. Vous pouvez supprimer ou bloquer un ami à tout moment.

## Trouver des personnes que vous connaissez

Dans **Fleet**, sous **Network** :

- « Vérifier lesquels de mes contacts ont une Machine » vous suggère des personnes que vous connaissez.
- « Permettre aux personnes qui ont mon adresse e-mail de me trouver » leur permet de vous trouver.

Les deux options sont activées par défaut et désactivées au niveau de sécurité Prudent. Vous pouvez désactiver l’une ou l’autre à tout moment. Votre choix est conservé. Les autres personnes peuvent vous trouver avec l’adresse e-mail associée à votre compte (toujours activée) et avec vos adresses connectées. Chacune dispose de son propre bouton sous **Trouvable par**, sauf les adresses partagées comme info@, qui restent désactivées jusqu’à ce que vous les activiez.

Les personnes que vous connaissez apparaissent immédiatement comme tâche lorsque vous activez cette option, puis au fur et à mesure qu’elles rejoignent le Network. Pour chacune, vous pouvez choisir **Ami** ou **Famille** (**Connecter** pour un collègue), **Pas maintenant** ou **Ne jamais suggérer** dans le menu ⋯. Une fois que vous êtes amis, la personne ne vous est plus suggérée. **Quitter le Network** vous en retire.

Les personnes trouvées apparaissent avec la mention **A une Machine** dans votre liste de personnes. L’app vérifie les adresses figurant dans vos messages et celles que vous avez ajoutées à une personne avec **Modifier**. Si quelqu’un s’est inscrit avec une autre adresse, ajoutez-la à sa fiche. Sur la page d’une personne trouvée, **Ajouter comme ami** envoie la même demande que **Connecter** (**Ajouter comme famille** se trouve dans le menu ⋯).

Pour une personne sans Machine, l’option **Inviter sur The Machine** ouvre le brouillon d’e-mail qu’elle recevra dans **Envoyer cet e-mail ?**. C’est le même e-mail que pour toute tâche, et vous pouvez le modifier. Rien n’est envoyé avant d’appuyer sur **Envoyer maintenant**. Si vous fermez le brouillon, l’invitation reste en attente comme tâche. Si aucune boîte mail ne peut envoyer le message, choisissez **Copier** ou **Ouvrir dans votre messagerie**.

Les numéros de téléphone sont également pris en compte : ceux des conversations WhatsApp avec les personnes à qui vous avez écrit ou que vous avez rencontrées, ainsi que ceux que vous avez ajoutés avec **Modifier**. Votre numéro WhatsApp associé et les numéros indiqués dans la section À propos de vous permettent aux autres de vous trouver. Chacun dispose de son propre bouton sous **Trouvable par**. Un numéro ne permet de trouver quelqu’un que si cette personne vous a également recherché ou si vous êtes amis. Personne ne peut donc essayer des numéros pour voir qui a une Machine.

## Planifier avec d’autres Machines

Quand une personne qui a une Machine écrit « rencontrons-nous la semaine prochaine », votre Machine demande à la sienne vos créneaux libres et trouve un horaire qui vous convient à toutes les deux, pendant vos heures de travail. Vous recevez chacun une tâche, par exemple « Rencontrer Alex Example », avec l’horaire indiqué dessous. Appuyez sur **Réserver**, **Autre horaire** ou **Pas nécessaire**. L’invitation est envoyée uniquement après que vous avez tous les deux appuyé sur Réserver.

Seules vos disponibilités sont transmises, de manière chiffrée de bout en bout, pour une durée maximale de 14 jours et par tranches de 15 minutes. Les événements privés sont considérés comme occupés. Une Machine ne peut faire une demande que si vous vous êtes écrit tous les deux. Définissez vos préférences dans **Ce que d’autres Machines peuvent demander à la mienne** : **Libre/occupé pour planifier** ou **Désactivé**, ainsi que la durée de vos réunions, la marge entre elles et vos horaires préférés. Chaque demande apparaît dans Activité, sous Agenda.

Un créneau est considéré comme libre uniquement si votre agenda l’indique. Votre Machine ne propose aucun créneau si aucun agenda n’est connecté, si elle n’a pas pu le consulter pendant une journée ou si la date est à plus de 30 jours. Les événements sur toute la journée sont considérés comme occupés s’ils sont marqués comme Occupé. Ceux marqués comme Libre ne le sont jamais. Un événement sur toute la journée ajouté par une tâche est marqué comme Libre, sauf si vous êtes absent ou déjà pris ces jours-là. Dans ce cas, un message « occupé » apparaît avant que vous l’ajoutiez.

Si la personne n’a pas de Machine ou ne répond pas, le brouillon d’e-mail contient un lien qui lui permet de choisir l’un de vos créneaux libres. Son choix apparaît comme une tâche avec **Réserver**. Rien n’est réservé avant que vous appuyiez dessus.

Le lien affiche uniquement les créneaux libres, selon les mêmes règles, et ne révèle rien d’autre à votre sujet. Il expire une fois la réunion réservée ou après 14 jours. Dans l’e-mail, il apparaît sous le texte « Choisir un horaire ». En bas de la page, le message indique « La Machine d’Alex a trouvé ces horaires. Découvrez la vôtre. », avec votre prénom. Désactivez cette option avec **Pied de page des liens de réservation**. Chaque lien et chaque choix apparaissent dans Activité.

## Une Machine sur votre propre ordinateur

Pour rejoindre le Network depuis une Machine que vous exécutez vous-même :

1. Dans le tableau de bord de votre Machine, ouvrez **Paramètres** et appuyez sur **Rejoindre le Network**.
2. Sur la page qui s’ouvre, connectez-vous (ou créez votre compte), puis confirmez. Votre Machine détecte automatiquement la connexion, sans redémarrage.

Si le Network ne reconnaît plus une Machine que vous avez déjà associée, ouvrez **Fleet** et appuyez sur **Associer à nouveau**. Connectez-vous et confirmez sur la page qui s’ouvre.

La méthode avec code fonctionne toujours : appuyez sur **Associer une Machine auto-hébergée** sur la page de votre compte à app.themachine.computer, puis exécutez `assistant fleet-pair` avec le code sur votre ordinateur et redémarrez. Le code ne fonctionne qu’une fois et expire au bout de 15 minutes.

Vous pouvez avoir jusqu’à 5 Machines par compte. Vous pouvez déconnecter chacune d’elles depuis cette page.
