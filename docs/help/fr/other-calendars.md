---
title: iCloud et autres agendas (CalDAV)
area: connections
summary: Réunions d’iCloud Calendar ou de tout agenda CalDAV, comme Fastmail, Nextcloud ou Zoho. Lecture seule.
covers: connector:icloud_calendar, connector:caldav
code: machine/sources/caldav_calendar.py, machine/sources/ical.py, machine/sources/calendar_setup.py
order: 14
translated: 265ca7be3a970814
---
## Ce que l’agenda lit

Vos réunions, avec leurs invités, salles et notes : celles de la semaine passée et du mois à venir au moment de la connexion, puis chaque modification. Elles apparaissent dans Agenda et dans la préparation des réunions, comme celles de Google ou Outlook. Tous les agendas du compte sont lus, ou seulement celui que vous indiquez.

L’accès est en lecture seule : aucune réunion n’est ajoutée, déplacée ni supprimée.

## Connecter iCloud Calendar

1. Créez un mot de passe spécifique à l’app sur [appleid.apple.com](https://appleid.apple.com), dans **Connexion et sécurité**. Celui que vous avez créé pour iCloud Mail fonctionne aussi.
2. Dans le tableau de bord, ouvrez **Connexions**, puis **Agenda**, et choisissez **iCloud Calendar**.
3. Saisissez votre identifiant Apple et le mot de passe spécifique à l’app, puis appuyez sur **Connecter**.

## Connecter un autre agenda

1. Ouvrez **Connexions**, puis **Agenda**, et choisissez **Autre agenda**.
2. Saisissez votre adresse e-mail et votre mot de passe. De nombreux fournisseurs demandent un mot de passe d’application, à créer dans les paramètres de votre compte.
3. Appuyez sur **Connecter**.

Le serveur est détecté pour Fastmail, Yahoo, Zoho et les serveurs qui l’annoncent. Le vôtre n’est pas détecté ? Ouvrez **Réglages du serveur** et saisissez son adresse CalDAV, comme `nextcloud.example.com/remote.php/dav`. **Seulement cet agenda** permet de lire un seul agenda, indiqué par son nom.

Pour les agendas Google ou Microsoft, choisissez plutôt **Google Agenda** ou **Outlook Calendar**.

## En cas de problème

- **Le serveur d’agenda a refusé le mot de passe** : vous l’avez modifié ou le mot de passe d’application a été supprimé. Connectez à nouveau l’agenda avec un nouveau mot de passe.
- **Le serveur d’agenda est injoignable** : une nouvelle tentative est lancée automatiquement. Si le problème persiste, vérifiez l’adresse dans Réglages du serveur.

## Supprimer la connexion

Ouvrez **Connexions**, puis l’agenda, **Détails**, puis **Déconnecter**. Les données déjà importées restent. Supprimez aussi le mot de passe d’application auprès de votre fournisseur.
