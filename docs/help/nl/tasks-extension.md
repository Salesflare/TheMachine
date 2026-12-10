---
title: The Machine: Tasks
area: connections
summary: Een browserextensie waarmee The Machine je taken in Todoist, Microsoft To Do en Google Tasks op het web kan bijhouden.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/popover.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: 9e3f0b449d2eed4e
---
## Wat de extensie doet

In Todoist, Microsoft To Do en Google Tasks op het web toont de extensie de status van je Machine op de taakregel, naast de datum en in de details van de geopende taak:

- Een status zoals **Concept klaar**, **Wacht op je antwoord** of **Wacht op hen**. Selecteer de status om het concept, resultaat of de vraag te bekijken zonder de lijst te verlaten.
- **Overdragen aan The Machine** bij een van je eigen taken die nog geen to-do is. Je Machine neemt die over als to-do en bereidt hem voor, net als een taak waarvan de deadline nadert.

Lees het concept helemaal door, scroll zo nodig naar het einde, om **Versturen** beschikbaar te maken. Gebruik **Doe het** om het werk te starten als die optie verschijnt. Met **Bewerken** open je de to-do op je Machine. Daar kun je vragen beantwoorden, concepten aanpassen en stappen bekijken waarvoor je meer ruimte nodig hebt.

Gebruik **Snoozen** om te kiezen wanneer de taak terugkomt, of **Niet nodig** om hem af te wijzen. Met **Ongedaan maken** maak je die actie ongedaan. Druk op Escape of klik buiten de pop-up om die te sluiten.

Zolang de extensie gekoppeld is, vervangt de status de regel **Openen in The Machine** in de notities van de taak. Zonder de extensie opent de link nog steeds de to-do. Oudere kopieën worden opgeruimd tijdens het synchroniseren. Je eigen notities blijven staan.

De extensie werkt met de taakapps die je hebt gekoppeld: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) of [Google Tasks](google-tasks.md). Een taak die je Machine nog niet heeft overgenomen, krijgt geen knop. Probeer het een paar minuten nadat je de taak hebt toegevoegd opnieuw.

## Wat de extensie leest

De extensie stuurt alleen taak-ID's naar je Machine. Op de pagina herkent de extensie de link en oude markering in de weergegeven notities, zodat die lokaal verborgen kunnen worden. De extensie stuurt je notities of taaktitels van die sites niet door en bewaart alleen de verbinding met je Machine.

Het is een aparte extensie, los van [Browsergeschiedenis](browser.md), en vraagt geen toegang tot je geschiedenis.

## De extensie koppelen

1. Voeg [The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd) toe vanuit de Chrome Web Store. Je kunt de extensie ook vanuit de store installeren in Edge, Brave en Arc. De instellingenpagina wordt geopend.
2. Log in op je Machine in dezelfde browser.
3. Voer het adres van je Machine in en klik op **Koppelen**.

Een Machine op je eigen computer heeft een adres van het type `https` nodig. Wanneer je de extensie koppelt, vraagt die toegang tot dat adres.

Klik op **Ontkoppelen** op de instellingenpagina van de extensie om te stoppen, of verwijder de extensie.

Heb je de extensie handmatig vanuit een zipbestand geïnstalleerd voordat die in de store stond? Verwijder die versie en installeer de versie uit de store. Alleen die versie wordt automatisch bijgewerkt.
