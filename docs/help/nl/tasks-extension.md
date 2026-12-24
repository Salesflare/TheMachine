---
title: The Machine: Tasks
area: connections
summary: Een browserextensie die The Machine toevoegt aan je taken in Todoist, Microsoft To Do en Google Tasks op het web.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/popover.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, machine/todos/task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: 5675de61e08da0d6
---
## Wat de extensie doet

In Todoist, Microsoft To Do en Google Tasks op het web toont de extensie de status van je Machine naast de datum op de taakregel en in de details van een geopende taak:

- Een status zoals **Concept klaar**, **Wacht op je antwoord** of **Wacht op hen**. Selecteer de status om het concept, resultaat of de vraag te bekijken zonder de lijst te verlaten.
- **Overdragen aan The Machine** bij een taak van jezelf die nog geen to-do is. Je Machine neemt de taak over als to-do en bereidt die voor, net als een taak met een naderende deadline.

Lees het concept helemaal door en scroll zo nodig naar het einde om **Versturen** in te schakelen. Gebruik **Doe het** om het werk te starten als die optie verschijnt. Met **Bewerken** open je de to-do op je Machine. Daar kun je vragen beantwoorden, concepten aanpassen en stappen bekijken waarvoor je meer ruimte nodig hebt.

Gebruik **Snoozen** om te kiezen wanneer de taak terugkomt, of **Niet nodig** om die af te wijzen. Met **Ongedaan maken** maak je die keuze ongedaan. Druk op Escape of klik buiten het pop-upvenster om het te sluiten.

Zolang de extensie is gekoppeld, vervangt de status de regel **Openen in The Machine** in de notities van de taak. Zonder de extensie opent de link de to-do nog steeds. Oudere vermeldingen worden tijdens het synchroniseren opgeruimd. Je eigen notities blijven behouden.

De extensie werkt met de taakapps die je hebt gekoppeld: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) of [Google Tasks](google-tasks.md). Bij een taak die je Machine nog niet heeft opgehaald, verschijnt geen knop. Probeer het een paar minuten nadat je de taak hebt toegevoegd opnieuw.

## Welke gegevens de extensie leest

De extensie stuurt alleen taak-ID's naar je Machine. Op de pagina herkent de extensie de link en oude markering in de weergegeven notities en verbergt die lokaal. De extensie stuurt geen notities of taaktitels van die sites door en bewaart alleen de verbinding met je Machine.

Het is een aparte extensie, los van [Browsergeschiedenis](browser.md), en vraagt geen toegang tot je browsergeschiedenis.

## De extensie koppelen

1. Voeg [The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd) toe vanuit de Chrome Web Store. Edge, Brave en Arc installeren de extensie daar ook. De instellingenpagina wordt geopend.
2. Log in bij je Machine in dezelfde browser.
3. Voer het adres van je Machine in en klik op **Koppelen**.

Een Machine op je eigen computer heeft een adres `https` nodig. Wanneer je de extensie koppelt, vraagt die toegang tot dat adres.

Klik op **Ontkoppelen** op de instellingenpagina van de extensie of verwijder de extensie om te stoppen.

Heb je de extensie handmatig uit een zipbestand geïnstalleerd voordat die in de store stond? Verwijder die versie en installeer de versie uit de store. Alleen die versie wordt automatisch bijgewerkt.
