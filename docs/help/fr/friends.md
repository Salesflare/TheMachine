---
title: Amis et Network
area: fleet
summary: Ajoutez des amis par leur nom d’utilisateur exact, trouvez des personnes que vous connaissez qui ont une Machine et associez une Machine sur votre propre ordinateur.
covers: friends
code: friends.py, network.py, meet.py, meet_app.py, dashboard.html
site: Pair a self-hosted Machine
order: 5
translated: 3bc4e8662c75de25
---
## Amis

Ajoutez quelqu’un en indiquant son nom d’utilisateur exact, dans l’onglet **Fleet**, sous Amis. Vos amis peuvent demander qui connaît une personne, obtenir du contexte avant une réunion et être mis en relation, et voir quand vous êtes occupé (uniquement les plages occupées, jamais leur contenu). Les jours où l’agenda ne permet pas de connaître vos disponibilités sont indiqués comme inconnus, jamais comme libres. Vous pouvez supprimer ou bloquer un ami à tout moment.

## Trouver des personnes que vous connaissez

Dans **Fleet**, sous **Network** :

- « Vérifier quels contacts ont une Machine » vous suggère des personnes que vous connaissez.
- « Permettre aux personnes qui ont mon adresse e-mail de me trouver » leur permet de vous trouver.

Les deux options sont activées par défaut et désactivées au niveau de sécurité Prudent. Vous pouvez désactiver l’une ou l’autre à tout moment, et votre choix est conservé. Les personnes peuvent vous trouver avec l’adresse e-mail de connexion à votre compte, toujours activée, et avec vos adresses connectées, chacune ayant son propre interrupteur sous **Trouvable par**. Les adresses partagées comme info@ restent désactivées jusqu’à ce que vous les activiez.

Les personnes que vous connaissez apparaissent immédiatement comme une tâche lorsque vous activez cette option, puis au fur et à mesure qu’elles rejoignent le Network. Pour chacune, vous pouvez choisir **Ami** et **Famille** (**Connecter** pour un collègue), **Pas maintenant** ou **Ne jamais suggérer** dans le menu ⋯. Une fois que vous êtes amis, la personne ne vous est plus suggérée. **Quitter le Network** vous retire du Network.

Les personnes trouvées apparaissent avec la mention **A une Machine** dans votre liste de personnes. La recherche porte sur les adresses figurant dans vos messages et celles que vous avez ajoutées à une personne avec **Modifier**. Si quelqu’un s’est inscrit avec une autre adresse, ajoutez-la à sa fiche. Sur la page d’une personne trouvée, **Ajouter comme ami** envoie la même demande que Connecter (**Ajouter comme famille** se trouve dans le menu ⋯).

Pour une personne sans Machine, l’option **Inviter sur The Machine** ouvre l’e-mail qu’elle recevra dans **Envoyer cet e-mail ?**. Vous pouvez le modifier si vous le souhaitez. Il s’agit du même e-mail que pour toute autre tâche. Rien n’est envoyé avant que vous choisissiez **Envoyer maintenant**. Si vous fermez la fenêtre, l’invitation reste une tâche. Si aucune boîte aux lettres ne permet l’envoi : **Copier** ou **Ouvrir dans votre messagerie**.

Les numéros de téléphone sont également pris en compte : ceux des conversations WhatsApp avec les personnes à qui vous avez écrit ou que vous avez rencontrées, ainsi que ceux que vous avez ajoutés avec **Modifier**. Votre numéro WhatsApp associé et les numéros indiqués dans la section À propos de vous permettent de vous trouver, chacun avec son propre interrupteur sous **Trouvable par**. Un numéro ne permet de trouver quelqu’un que si cette personne vous a aussi recherché ou si vous êtes amis. Personne ne peut donc essayer des numéros pour savoir qui a une Machine.

## Planifier avec d’autres Machines

Lorsqu’une personne qui a une Machine écrit « retrouvons-nous la semaine prochaine », votre Machine demande à la sienne vos créneaux libres et en trouve un qui vous convient à tous les deux, pendant vos heures de travail. Une tâche apparaît pour chacun, par exemple « Rencontrer Alex Example », avec l’horaire indiqué en dessous. Choisissez **Réserver**, **Autre horaire** ou **Pas nécessaire**. L’invitation n’est envoyée que lorsque vous avez tous les deux choisi Réserver.

Seules les informations libre ou occupé sont transmises, chiffrées de bout en bout, pour une durée maximale de 14 jours et par tranches de 15 minutes. Les événements privés sont considérés comme occupés. Une Machine ne peut faire une demande que si vous vous êtes envoyé des e-mails l’un à l’autre. Configurez cette option sous **Ce que d’autres Machines peuvent demander à la mienne** : **Libre/occupé pour planifier** ou **Désactivé**, ainsi que la durée de vos réunions, le délai entre elles et vos horaires préférés. Chaque demande apparaît dans Activité, sous Agenda.

Un créneau est considéré comme libre uniquement si votre agenda l’indique. Votre Machine ne propose aucun créneau si aucun agenda n’est connecté, si elle n’a pas pu le lire pendant une journée ou si le créneau se situe à plus de 30 jours. Les événements sur toute la journée sont considérés comme occupés lorsqu’ils sont marqués Occupé. Ceux marqués Libre ne le sont jamais. Un événement sur toute la journée ajouté par une tâche est marqué Libre, sauf si vous êtes absent ou déjà pris ces jours-là. Dans ce cas, il est indiqué « occupé » avant que vous l’ajoutiez.

S’il n’y a pas de Machine ou si elle ne répond pas, le brouillon d’e-mail contient un lien qui permet à la personne de choisir l’un de vos créneaux libres. Son choix apparaît sous forme de tâche avec **Réserver**. Rien n’est réservé avant que vous choisissiez cette option.

Le lien affiche uniquement les créneaux libres, selon les mêmes règles, et aucune autre information vous concernant. Il expire une fois la réunion réservée ou après 14 jours. Dans l’e-mail, il est indiqué « Choisir un horaire ». En bas de la page, le texte indique « La Machine d’Alex a trouvé ces horaires. Lancez la vôtre. », avec votre prénom. Désactivez cette option avec **Pied de page des liens de réservation**. Chaque lien et chaque choix apparaissent dans Activité.

## Une Machine sur votre propre ordinateur

Pour rejoindre le Network depuis une Machine que vous gérez vous-même :

1. Dans le tableau de bord de votre Machine, ouvrez **Paramètres**, puis choisissez **Rejoindre le Network**.
2. Sur la page qui s’ouvre, connectez-vous ou créez votre compte, puis confirmez. Votre Machine prend en compte le changement automatiquement, sans redémarrage.

Si le Network ne reconnaît plus une Machine que vous avez déjà associée, ouvrez **Fleet** et choisissez **Associer à nouveau**. Connectez-vous et confirmez sur la page qui s’ouvre.

La méthode avec code fonctionne toujours : choisissez **Associer une Machine auto-hébergée** sur la page de votre compte à app.themachine.computer, puis exécutez `assistant fleet-pair` avec le code sur votre ordinateur et redémarrez. Le code ne fonctionne qu’une fois et expire après 15 minutes.

Vous pouvez associer jusqu’à 5 Machines par compte. Vous pouvez déconnecter chacune d’elles depuis cette page.
