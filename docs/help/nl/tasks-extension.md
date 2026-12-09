---
title: The Machine: Tasks
area: connections
summary: Een browserextensie die The Machine toevoegt aan je taken in Todoist, Microsoft To Do en Google Tasks op het web.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: dbb692edd935ef3e
---
## Wat de extensie doet

In Todoist, Microsoft To Do en Google Tasks op het web voegt de extensie een kleine knop toe aan je taken:

- **The Machine** bij een taak die op je Machine een to-do is. De knop opent die to-do met het concept, de gevonden informatie en **Doe het**.
- **Overdragen aan The Machine** bij een van je eigen taken die nog geen to-do is. Je Machine voegt de taak toe als to-do en bereidt hem voor, net als een taak met een deadline.

Er wordt niets automatisch verstuurd of gedaan. Je keurt elke stap nog steeds goed op je Machine.

De taak die je open hebt, krijgt ook een knop rechtsonder. In Microsoft To Do is dat de enige knop.

De extensie werkt met de taakapps die je hebt gekoppeld: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) of [Google Tasks](google-tasks.md). Een taak die je Machine nog niet heeft opgehaald, krijgt geen knop. Probeer het een paar minuten nadat je de taak hebt toegevoegd opnieuw.

## Welke gegevens de extensie leest

Alleen de id's van de taken op die pagina's en het adres van de taak die je open hebt. Nooit de titel of notities van een taak, of iets anders op de pagina. De extensie stuurt de id's alleen naar je Machine en bewaart alleen met welke Machine hij is gekoppeld.

Het is een aparte extensie van [Browsergeschiedenis](browser.md) en vraagt geen toegang tot je geschiedenis.

## Koppelen

1. Voeg [The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd) toe vanuit de Chrome Web Store. Edge, Brave en Arc installeren de extensie daar ook. De instellingenpagina wordt geopend.
2. Log in op je Machine in dezelfde browser.
3. Vul het adres van je Machine in en druk op **Koppelen**.

Een Machine op je eigen computer heeft een adres van `https` nodig. De extensie vraagt om toegang tot dat adres wanneer je hem koppelt.

Druk op **Ontkoppelen** op de instellingenpagina van de extensie om te stoppen, of verwijder de extensie.

Heb je de extensie handmatig geïnstalleerd vanuit een zipbestand voordat hij in de store stond? Verwijder die versie en installeer de versie uit de store. Alleen die versie wordt automatisch bijgewerkt.
