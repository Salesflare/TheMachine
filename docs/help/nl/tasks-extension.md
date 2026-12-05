---
title: The Machine: Tasks
area: connections
summary: Een browserextensie die The Machine toevoegt aan je taken in Todoist, Microsoft To Do en Google Tasks op het web.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: a869d7ef654eb330
---
## Wat de extensie doet

In Todoist, Microsoft To Do en Google Tasks op het web verschijnt een kleine knop bij je taken:

- **The Machine** bij een taak die op je Machine als to-do staat. De knop opent die to-do met het concept, wat The Machine heeft gevonden en **Doe het**.
- **Overdragen aan The Machine** bij een eigen taak die nog geen to-do is. Je Machine neemt die over als to-do en bereidt hem voor, net als een taak waarvan de deadline nadert.

Er wordt niets vanzelf verstuurd of uitgevoerd. Je keurt elke stap op je Machine nog steeds goed.

Ook de taak die je open hebt, krijgt rechtsonder een knop. In Microsoft To Do krijgt alleen die taak een knop.

De extensie werkt met de taakapps die je hebt gekoppeld: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) of Google Tasks. Een taak die je Machine nog niet heeft opgehaald, krijgt geen knop. Probeer het een paar minuten nadat je de taak hebt toegevoegd opnieuw.

## Wat de extensie leest

Alleen de id's van de taken op die pagina's en het adres van de taak die je open hebt. Nooit de titel van een taak, notities of iets anders op de pagina. De extensie stuurt de id's alleen naar je Machine en onthoudt alleen met welke Machine hij is gekoppeld.

Het is een aparte extensie van [Browsergeschiedenis](browser.md) en vraagt geen toegang tot je browsergeschiedenis.

## Koppelen

1. Installeer The Machine: Tasks in Chrome of Edge. De instellingenpagina wordt geopend.
2. Log in op je Machine in dezelfde browser.
3. Vul het adres van je Machine in en druk op **Koppelen**.

Een Machine op je eigen computer heeft een `https`-adres nodig. Wanneer je de extensie koppelt, vraagt hij toegang tot dat adres.

Stoppen kan door op **Ontkoppelen** te drukken op de instellingenpagina van de extensie, of door de extensie te verwijderen.

## Voordat de extensie in de store staat

Download `the-machine-tasks-extension-<version>.zip` uit de nieuwste release op [GitHub](https://github.com/Salesflare/TheMachine/releases) en pak het bestand uit. Open `chrome://extensions` (in Edge: `edge://extensions`), zet **Ontwikkelaarsmodus** aan, klik op **Uitgepakte extensie laden** en selecteer de uitgepakte map.
