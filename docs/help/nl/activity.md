---
title: Activiteit
area: settings
summary: Eén lijst met alles wat The Machine voor je heeft gedaan, nieuwste bovenaan: berichten, documenten, antwoorden van Fleet, inzichten, koppelingen en meer.
covers: settings:activity
code: machine/runs/activity_log.py, dashboard/settings-activity.js
order: 2
keywords: log, history, audit, what did it do, sent, refused, blocked
translated: 9047874a3edebf75
---
## Wat je ziet

Open **Instellingen** en **Activiteit**. Elke regel is één ding dat The Machine heeft gedaan, per dag gesorteerd van nieuw naar oud:

- wat hij heeft gedaan en hoe het is afgelopen: verstuurd, geweigerd, mislukt of ongedaan gemaakt; bij een bericht dat [later wordt verstuurd](send-later.md) zie je ook wanneer het is ingepland, gewijzigd of geannuleerd
- wanneer het gebeurde, welk account of welke app hij gebruikte en [waardoor het kon](activity.md#what-allowed-it)
- een link naar de to-do, als die er is
- bij een AI die je hebt gekoppeld, zoals ChatGPT of Claude: de naam met **(gekoppelde AI)**, zodat je die kunt onderscheiden van The Machine zelf

Je ziet berichten en antwoorden, wijzigingen in documenten en afspraken, stappen op het web, fixes die hij heeft samengevoegd, codeeragents, vragen aan en antwoorden van Fleet, inzichten die naar het The Machine-team zijn gestuurd, skills, Graph-imports, feiten die je in de chat hebt gevraagd te vergeten (met **Ongedaan maken**), toegevoegde of verwijderde koppelingen en elke keer dat ons team heeft meegekeken onder [Toegang voor support](get-support.md#support-access), ook als dat is geweigerd.

## Waardoor het kon

Bij elk bericht, elke wijziging in een document of afspraak, elke stap op het web en elke samengevoegde fix staat wat ervoor zorgde dat die werd uitgevoerd, op het moment zelf:

- **Goedgekeurd in de to-do** of **Goedgekeurd in Telegram**: je tikte op **Versturen**, **Bevestigen** of **Samenvoegen**
- **Goedgekeurd met je stem**: je zei ja in Talk
- Bij een [gekoppelde AI](ai-connections.md#send-when-i-say-so) vermeldt Activiteit welke AI om verzending vroeg en citeert hij de woorden die de AI heeft opgegeven. Je kunt de verzending hier ongedaan maken totdat die begint. De opgegeven woorden staan niet in de kennisexport.
- **Goedgekeurd met Siri**: je gaf Siri toestemming via haar eigen bevestiging in de iPhone-app
- **‘Doe het’ getikt**: je tikte op Doe het in de to-do
- **Gevraagd in de chat**: je vroeg er in een bericht om. Het begin van je bericht staat tussen aanhalingstekens. Het citaat wordt alleen getoond zolang die woorden nog in je eigen bericht staan.
- **Opvolging, vanzelf verstuurd**, **Kleine fix, vanzelf gemerged**, **Nieuw privédocument, vanzelf gemaakt** of **Vooraf voorbereid, vanzelf**: een instelling van jou of een van de eigen regels van The Machine
- **Geen goedkeuring vastgelegd**: er is niets over vastgelegd. Het komt ook in onze [foutrapporten](error-reports.md) terecht, zodat we kunnen achterhalen welke route dit heeft gemist.

Bij Stappen op het web zie je ook uitvoeringen van een to-do waarbij op een pagina is geklikt of getypt, met de reden waarom die uitvoering kon plaatsvinden. Werk dat na een snooze doorgaat, behoudt de reden van vóór de snooze.

Oudere regels, van voordat dit werd vastgelegd, houden hun oude bewoordingen, zoals **Na je OK**.

## Filteren

Kies bovenaan een soort in de lijst, zoals **Berichten** of **Fleet**. **Geweigerd of geblokkeerd** toont alleen wat niet is uitgevoerd en waarom. Met **Meer tonen** laad je oudere regels.

## Andere plekken

De chat bij een to-do vertelt nog steeds zijn eigen verhaal; Activiteit linkt ernaartoe. In Fleet toont **Activiteit** dezelfde regels voor je Fleets en inzichten, met **Intrekken** bij een inzicht. Open in Instellingen onder **Beveiliging** de optie **Bekijk elke blik in Activiteit** om te zien wanneer ons team heeft meegekeken.

Activiteit laat alleen zien wat er is gebeurd. Het verandert nooit wat The Machine mag doen.
