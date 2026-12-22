---
title: Exchange Server
area: connections
summary: Réunions d’un Exchange Server géré par votre entreprise (2013 à 2019 ou Subscription Edition). En lecture seule.
covers: connector:exchange
code: machine/sources/ews_calendar.py, machine/sources/calendar_setup.py
order: 16
translated: 13b3e249b4e7a640
---
## Contenu récupéré

Vos réunions, avec leurs invités, salles et notes : celles de la semaine passée et du mois à venir lors de la connexion, puis chaque modification. Elles apparaissent dans Agenda et dans la préparation des réunions.

La connexion est en lecture seule : elle n’ajoute, ne déplace ni ne supprime jamais de réunion. Les e-mails d’Exchange Server ne sont pas encore récupérés.

## Microsoft 365 ou Exchange Server ?

Exchange Server est hébergé par votre entreprise. Microsoft 365 (Exchange Online) est le service cloud de Microsoft : choisissez plutôt **Outlook Calendar**.

Saisissez d’abord votre adresse. Si elle est associée à Microsoft 365, le formulaire vous l’indique et affiche **Se connecter avec Microsoft** à la place du champ du mot de passe. La page de connexion à Outlook Calendar s’ouvre, sans demander de mot de passe. Si rien n’est détecté au bout de quelques secondes, ou si votre entreprise gère son propre serveur, le formulaire du mot de passe reste affiché.

## Connexion

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Agenda**, et choisissez **Exchange Server**.
2. Saisissez votre adresse e-mail professionnelle et votre mot de passe Windows.
3. Appuyez sur **Connecter**.

Le serveur est détecté à partir de votre adresse (Autodiscover). S’il n’est pas détecté, ouvrez **Réglages du serveur** et saisissez le serveur indiqué par votre équipe informatique pour Outlook, par exemple `mail.example.com`. Si vous vous connectez avec un nom différent de votre adresse, saisissez-le dans **Nom d’utilisateur** sous la forme `DOMAIN\name`.

La connexion utilise NTLM ou Basic, uniquement via https.

## En cas de problème

- **Le serveur d’agenda a refusé le mot de passe** : votre mot de passe Windows a changé. Reconnectez le serveur.
- **Une boîte aux lettres Microsoft 365** : votre boîte aux lettres a été transférée vers Microsoft 365. Déconnectez-la, puis connectez **Outlook Calendar**.
- **Le serveur d’agenda est injoignable** : une nouvelle tentative est effectuée automatiquement. Certains serveurs sont accessibles uniquement depuis le réseau de l’entreprise ou le VPN.

## Supprimer la connexion

Ouvrez **Connexions**, puis l’agenda, sélectionnez **Détails**, puis **Déconnecter**. Les données déjà importées restent.
