---
title: The Machine: Tasks
area: connections
summary: Een browserextensie waarmee je The Machine gebruikt voor je taken in Todoist, Microsoft To Do en Google Tasks op het web.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: 73d63f0fbdb08c83
---
## Wat de extensie doet

In Todoist, Microsoft To Do en Google Tasks op het web voegt de extensie een kleine knop toe aan je taken:

- **The Machine** bij een taak die een to-do op je Machine is. Hiermee open je die to-do, met het concept, wat hij heeft gevonden en **Doe het**.
- **Overdragen aan The Machine** bij een van je eigen taken die nog geen to-do is. Je Machine neemt die over als to-do en bereidt hem voor, net als een taak waarvan de deadline is aangebroken.

Er wordt niets automatisch verstuurd of gedaan. Je keurt elke stap nog steeds goed op je Machine.

Rechtsonder staat ook een knop voor de taak die je open hebt staan. In Microsoft To Do staat alleen die knop.

De extensie werkt met de taakapps die je hebt gekoppeld: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) of Google Tasks. Een taak die je Machine nog niet heeft geïmporteerd, krijgt geen knop. Probeer het een paar minuten nadat je de taak hebt toegevoegd opnieuw.

## Wat de extensie leest

Alleen de id's van de taken op die pagina's en het adres van de taak die je open hebt staan. Nooit de titel of notities van een taak, of iets anders op de pagina. De extensie stuurt de id's alleen naar je Machine en onthoudt alleen met welke Machine de extensie is gekoppeld.

Het is een aparte extensie naast [Browsergeschiedenis](browser.md) en vraagt geen toegang tot je browsergeschiedenis.

## Koppelen

1. Voeg [The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd) toe vanuit de Chrome Web Store. Edge, Brave en Arc installeren de extensie daar ook. De instellingenpagina wordt geopend.
2. Log in op je Machine in dezelfde browser.
3. Vul het adres van je Machine in en klik op **Koppelen**.

Een Machine op je eigen computer heeft een `https`-adres nodig. Wanneer je de extensie koppelt, vraagt die om toegang tot dat adres.

Klik op **Ontkoppelen** op de instellingenpagina van de extensie om te stoppen, of verwijder de extensie.

Heb je de extensie handmatig vanuit een zipbestand geïnstalleerd voordat die in de store stond? Verwijder die versie en installeer de versie uit de store. Alleen die versie wordt automatisch bijgewerkt.
