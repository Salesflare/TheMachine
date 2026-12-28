---
title: Proton Calendar et liens d’agenda (ICS)
area: connections
summary: Réunions issues du lien de partage d’un agenda : Proton Calendar, agendas publiés, agendas scolaires ou sportifs. En lecture seule.
covers: connector:proton_calendar, connector:ics
code: machine/sources/ics_feed.py, machine/sources/ical.py, machine/sources/calendar_setup.py
order: 15
translated: 4d06005da669f706
---
## Données consultées

Les événements de l’agenda associé au lien, y compris les événements récurrents et les fuseaux horaires : la semaine passée et le mois à venir, puis chaque modification. Ils s’affichent dans Agenda et dans la préparation des réunions.

Le lien donne uniquement un accès en lecture : il ne modifie donc jamais une réunion. Le lien est vérifié au maximum toutes les 15 minutes. Selon Proton, les modifications peuvent mettre quelques heures à apparaître via le lien.

## Connecter Proton Calendar

Proton Calendar ne propose pas d’autre moyen d’accès aux applications : il faut donc utiliser un lien de partage.

1. Ouvrez Proton Calendar sur le Web, à l’adresse calendar.proton.me. Vous ne pouvez pas créer de lien de partage dans ses applications mobiles.
2. Allez dans **Paramètres**, **Tous les paramètres**, **Agendas**, puis sélectionnez l’agenda.
3. Sous **Partager avec tout le monde**, appuyez sur **Créer un lien**, puis sélectionnez **Vue complète**. La vue limitée indique seulement quand vous êtes occupé.
4. Appuyez sur **Copier le lien**.
5. Dans le tableau de bord, ouvrez **Connexions**, puis **Agenda**, sélectionnez **Proton Calendar**, collez le lien et appuyez sur **Connecter**.

## Connecter un autre lien d’agenda

Sélectionnez **Lien d’agenda (ICS)** et collez le lien : une adresse https ou webcal qui se termine par .ics, comme un agenda public iCloud, un agenda Outlook publié ou l’agenda scolaire de votre enfant.

## Garder le lien privé

Toute personne qui possède le lien peut consulter l’agenda. The Machine le protège comme un mot de passe : il n’apparaît jamais dans un journal ni à l’écran. Pour le désactiver, supprimez le lien là où vous l’avez créé, puis appuyez ici sur **Déconnecter**.

## En cas de problème

- **Le lien d’agenda ne fonctionne plus** : le lien a été supprimé ou modifié. Créez-en un nouveau et reconnectez-le.
- **Le serveur d’agenda est injoignable** : une nouvelle tentative est lancée automatiquement.
