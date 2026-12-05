---
title: The Machine: Tasks
area: connections
summary: Een browserextensie waarmee je The Machine gebruikt bij je taken in Todoist, Microsoft To Do en Google Tasks op het web.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: c1d81dfe47bea020
---
## Wat de extensie doet

In Todoist, Microsoft To Do en Google Tasks op het web verschijnt een kleine knop bij je taken:

- **The Machine** bij een taak die een to-do op je Machine is. De knop opent die to-do, met het concept, wat hij heeft gevonden en **Doe het**.
- **Overdragen aan The Machine** bij een van je eigen taken die nog geen to-do is. Je Machine neemt de taak over als to-do en bereidt hem voor, alsof de deadline eraan komt.

Er wordt niet vanzelf iets verstuurd of gedaan. Je keurt elke stap nog steeds goed op je Machine.

In Microsoft To Do verschijnt de knop bij de taak die je hebt geopend.

De extensie werkt met de taakapps die je hebt gekoppeld: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) of Google Tasks. Bij een taak die je Machine nog niet heeft binnengehaald, verschijnt geen knop. Probeer het een paar minuten nadat je de taak hebt toegevoegd opnieuw.

## Welke gegevens de extensie leest

Alleen de ID's van de taken op die pagina's en het adres van de taak die je hebt geopend. Nooit de titel of notities van een taak, of iets anders op de pagina. De extensie stuurt de ID's alleen naar je Machine en bewaart alleen met welke Machine hij is gekoppeld.

Het is een aparte extensie, los van [Browsergeschiedenis](browser.md), en vraagt niet om toegang tot je geschiedenis.

## De extensie koppelen

1. Installeer The Machine: Tasks in Chrome of Edge. De instellingenpagina wordt geopend.
2. Log in op je Machine in dezelfde browser.
3. Voer het adres van je Machine in en klik op **Koppelen**.

Een Machine op je eigen computer heeft een adres met `https` nodig. Wanneer je koppelt, vraagt de extensie om toegang tot dat adres.

Klik op **Ontkoppelen** op de instellingenpagina van de extensie of verwijder de extensie om te stoppen.

## Voordat de extensie in de store staat

Download `the-machine-tasks-extension-<version>.zip` van de nieuwste release op [GitHub](https://github.com/Salesflare/TheMachine/releases) en pak het uit. Open `chrome://extensions` (in Edge: `edge://extensions`), schakel de ontwikkelaarsmodus in, klik op Uitgepakte extensie laden en selecteer de uitgepakte map.
