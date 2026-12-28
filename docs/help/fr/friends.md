---
title: Les amis et le Network
area: fleet
summary: Ajoutez des amis avec leur nom d’utilisateur, trouvez les personnes que vous connaissez qui ont une Machine et associez une Machine sur votre propre ordinateur.
covers: friends
code: machine/fleet/friends.py, machine/fleet/network.py, machine/fleet/meet.py, machine/app/meet.py, dashboard.html
site: Pair a self-hosted Machine
order: 5
translated: 91652e76e1d13cf1
---
## Amis

Ajoutez quelqu’un avec son nom d’utilisateur exact dans l’onglet **Fleet**, sous Amis. Vos amis peuvent demander qui connaît quelqu’un, obtenir le contexte des réunions et des mises en relation, et voir quand vous êtes occupé (uniquement vos périodes d’indisponibilité, jamais leur raison). Les jours pour lesquels votre agenda ne donne aucune indication apparaissent comme inconnus, jamais comme libres. Vous pouvez supprimer ou bloquer un ami à tout moment.

## Trouver les personnes que vous connaissez

Dans **Fleet**, sous **Network** :

- « Vérifier lesquels de mes contacts ont une Machine » vous suggère des personnes que vous connaissez.
- « Permettre aux personnes qui ont mon e-mail de me trouver » leur permet de vous trouver.

Les deux options sont activées par défaut et désactivées au niveau de sécurité Prudent. Vous pouvez désactiver l’une ou l’autre à tout moment. Votre choix est conservé. Les personnes peuvent vous trouver avec l’adresse e-mail utilisée pour vous connecter (toujours activée) et vos adresses connectées, chacune avec son propre bouton sous **Trouvable par**, à l’exception des adresses partagées comme info@, qui restent désactivées jusqu’à ce que vous les activiez.

Les personnes que vous connaissez apparaissent immédiatement sous forme de tâche quand vous activez cette option, puis à mesure qu’elles rejoignent le Network. Pour chacune, vous pouvez choisir **Ami** ou **Famille** (**Connecter** pour un collègue), **Pas maintenant** ou **Ne jamais suggérer** dans le menu ⋯. Une fois que vous êtes amis, cette personne ne vous est plus suggérée. **Quitter le Network** vous en retire.

Les personnes trouvées apparaissent avec la mention **A une Machine** dans votre liste de personnes. La recherche porte sur les adresses dans vos messages et celles que vous avez ajoutées à une personne avec **Modifier**. Si quelqu’un s’est inscrit avec une autre adresse, ajoutez-la à sa fiche. Sur la page d’une personne trouvée, **Ajouter comme ami** envoie la même demande que Connecter (**Ajouter comme famille** se trouve dans le menu ⋯).

Pour une personne sans Machine, l’option **Inviter sur The Machine** ouvre l’e-mail qu’elle recevra, dans la fenêtre **Envoyer cet e-mail ?**. Vous pouvez le modifier si vous le souhaitez. Rien n’est envoyé avant de cliquer sur **Envoyer maintenant**. Si vous fermez la fenêtre, l’invitation reste sous forme de tâche. Si aucune boîte mail ne peut envoyer de message : **Copier** ou **Ouvrir dans votre messagerie**.

Les numéros de téléphone sont également pris en compte : ceux des conversations WhatsApp avec les personnes à qui vous avez écrit ou que vous avez rencontrées, ainsi que ceux que vous avez ajoutés avec **Modifier**. Votre numéro WhatsApp associé et les numéros indiqués dans À propos de vous permettent de vous trouver, chacun avec son propre bouton sous **Trouvable par**. Un numéro ne permet de trouver quelqu’un que si cette personne vous a aussi recherché ou si vous êtes amis. Personne ne peut donc essayer des numéros pour savoir qui a une Machine.

## Planifier avec d’autres Machines

Quand une personne qui a une Machine écrit « retrouvons-nous la semaine prochaine », votre Machine demande à la sienne ses disponibilités et trouve un horaire qui vous convient à tous les deux, pendant vos heures de travail. Vous recevez chacun une tâche, comme « Rencontrer Alex Exemple », avec l’horaire indiqué en dessous. Touchez **Réserver**, **Autre horaire** ou **Pas nécessaire**. L’invitation est envoyée seulement après que vous avez tous les deux touché Réserver.

Seules les disponibilités sont transmises, chiffrées de bout en bout, pour une période maximale de 14 jours et arrondies à 15 minutes. Les événements privés sont considérés comme occupés. Une Machine ne peut faire une demande que si vous vous êtes envoyé des e-mails l’un à l’autre. Configurez cette option sous **Ce que d’autres Machines peuvent demander à la mienne** : **Libre/occupé pour planifier** ou **Désactivé**, ainsi que la durée de vos réunions, le délai entre elles et vos horaires préférés. Chaque demande apparaît dans Activité, sous Agenda.

Un horaire est considéré comme libre uniquement si votre agenda l’indique. Votre Machine ne propose aucun horaire si aucun agenda n’est connecté, s’il n’a pas pu être lu depuis un jour ou pour une date située à plus de 30 jours. Les événements sur toute la journée sont considérés comme occupés s’ils sont marqués Occupé. Ceux marqués Libre ne le sont jamais. Un événement sur toute la journée ajouté par une tâche est marqué Libre, sauf si vous êtes absent ou avez déjà bloqué ces jours. Dans ce cas, l’événement est indiqué comme « occupé » avant que vous l’ajoutiez.

S’il n’y a pas de Machine en face ou si elle ne répond pas, le brouillon d’e-mail contient un lien qui permet à la personne de choisir l’un de vos horaires libres. Son choix devient une tâche avec l’option **Réserver**. Rien n’est réservé avant que vous ne touchiez cette option.

Une connexion avec Google qui [ne fait que lire votre agenda](google-calendar.md#what-it-can-do) ne peut pas réserver. Votre Machine ne demande alors pas de disponibilités à la sienne : le brouillon de votre e-mail contient ce lien. Quand cette personne choisit un horaire, cliquer sur **Réserver** vous prépare un e-mail avec l’horaire, à vérifier et à envoyer.

Le lien ne montre que les horaires libres, selon les mêmes règles, et aucune autre information vous concernant. Il expire une fois la réunion réservée ou au bout de 14 jours. L’e-mail affiche le texte « Choisir un horaire ». En bas de page, le message « La Machine d’Alex a trouvé ces horaires. Obtenez la vôtre. » apparaît, avec votre prénom. Désactivez-le avec **Pied de page des liens de réservation**. Chaque lien et chaque choix apparaissent dans Activité.

## Une Machine sur votre propre ordinateur

Pour rejoindre le Network depuis une Machine que vous gérez vous-même :

1. Dans le tableau de bord de votre Machine, ouvrez **Paramètres** et cliquez sur **Rejoindre le Network**.
2. Sur la page qui s’ouvre, connectez-vous (ou créez votre compte), puis confirmez. Votre Machine s’associe toute seule, sans redémarrage.

Si le Network ne reconnaît plus une Machine que vous avez déjà associée, ouvrez **Fleet** et cliquez sur **Associer à nouveau**. Connectez-vous et confirmez sur la page qui s’ouvre.

Vous pouvez toujours utiliser la méthode avec un code : cliquez sur **Associer une Machine auto-hébergée** dans la page de votre compte sur app.themachine.computer, puis exécutez `assistant fleet-pair` avec le code sur votre ordinateur et redémarrez. Le code ne fonctionne qu’une fois et expire au bout de 15 minutes.

Vous pouvez associer jusqu’à 5 Machines par compte. Vous pouvez déconnecter chacune d’elles depuis cette page.
