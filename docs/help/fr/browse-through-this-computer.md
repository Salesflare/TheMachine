---
title: Naviguer via votre application de bureau
area: troubleshooting
summary: Faites transiter le navigateur de votre Machine hébergée par l’ordinateur où tourne l’application de bureau. Les sites verront ainsi votre propre connexion Internet.
code: desktop/src/exit.rs, desktop/src/settings.rs
keywords: desktop app, exit node, home internet, office, ip address, linkedin, sign in, proxy
order: 5
translated: d70f93274f6f34f2
---
Certains sites, comme LinkedIn, refusent les connexions depuis un navigateur hébergé dans le cloud. Une fois connectée à l’[application de bureau](desktop-app.md), votre Machine hébergée pourra faire transiter son navigateur par cet ordinateur. Les sites verront alors la connexion Internet de votre domicile ou de votre bureau, et non celle d’un centre de données.

## Activer

Cette fonctionnalité sera bientôt disponible pour les Machines hébergées, mais elle n’est pas encore activée pour elles. Dès que votre Machine en dispose, elle est activée par défaut. Dans les Paramètres de l’application de bureau, le réglage **Autoriser ma Machine à naviguer via cet ordinateur** vous permet de la désactiver. Votre Machine repassera alors immédiatement par sa connexion directe pour accéder aux sites.

Lorsque le navigateur de votre Machine utilise cette connexion, l’encadré du robot et l’icône de l’application dans la barre des menus ou la barre des tâches affichent **Votre Machine navigue via cet ordinateur**.

## Ce qui transite par cet ordinateur

Seul le navigateur de votre Machine transite par cet ordinateur pour accéder aux sites web : les ports 80 et 443 sur des adresses Internet publiques. L’application ne se connecte jamais à cet ordinateur lui-même, à votre réseau domestique ou professionnel, ni à d’autres adresses privées. Elle n’ouvre aucun port sur votre ordinateur. Le débit est limité à 4 Mo/s en téléchargement, 1 Mo/s en envoi et 2 Go par jour.

## Lorsque l’ordinateur est éteint

Le navigateur de votre Machine accède directement à Internet depuis votre Machine, puis repasse par l’ordinateur dès que l’application fonctionne à nouveau.
