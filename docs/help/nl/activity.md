---
title: Activiteit
area: settings
summary: Eén lijst met alles wat The Machine voor je heeft gedaan, nieuwste eerst: berichten, documenten, antwoorden van Fleet, inzichten, koppelingen en meer.
covers: settings:activity
code: activity_log.py, dashboard/settings-activity.js
order: 2
keywords: log, history, audit, what did it do, sent, refused, blocked
translated: 5800e9964ab89419
---
## Wat je ziet

Open **Instellingen** en dan **Activiteit**. Elke regel laat één ding zien dat The Machine heeft gedaan, per dag gesorteerd van nieuw naar oud:

- wat hij heeft gedaan en hoe het is afgelopen: verstuurd, geweigerd, mislukt of ongedaan gemaakt; bij een bericht dat [later wordt verstuurd](send-later.md) zie je ook wanneer het was ingepland, gewijzigd of geannuleerd
- wanneer het gebeurde, welk account of welke app hij heeft gebruikt en [wat het toestond](activity.md#what-allowed-it)
- een link naar de bijbehorende to-do, als die er is
- bij een AI die je hebt gekoppeld, zoals ChatGPT of Claude: de naam met **(connected AI)**, zodat je die kunt onderscheiden van The Machine zelf

Je ziet er berichten en antwoorden, wijzigingen in documenten en afspraken, stappen op het web, fixes die hij heeft samengevoegd, codeerassistenten, vragen en antwoorden van Fleet, inzichten die naar het team van The Machine zijn gestuurd, skills, imports naar Graph, feiten die je de chat hebt gevraagd te vergeten (met **Ongedaan maken**), toegevoegde of verwijderde koppelingen en elke inzage door ons team onder [Toegang door support](get-support.md#support-access), ook als die is geweigerd.

## Wat het toestond

Bij elk bericht, elke wijziging in een document of afspraak, elke stap op het web en elke samengevoegde fix staat wat die op dat moment heeft toegestaan:

- **Goedgekeurd in de to-do** of **Goedgekeurd in Telegram**: je tikte op Versturen, Bevestigen of Samenvoegen
- **Goedgekeurd met je stem**: je zei ja in Talk
- Bij een [gekoppelde AI](ai-connections.md#send-when-i-say-so) vermeldt Activiteit welke AI om verzending vroeg en citeert hij de woorden die de AI heeft gerapporteerd. Je kunt de verzending hier ongedaan maken totdat die begint. De gerapporteerde woorden staan niet in de kennisexport.
- **Goedgekeurd met Siri**: je bevestigde het verzoek van Siri zelf in de iPhone-app
- **‘Doe het’ getikt**: je tikte op Doe het bij de to-do
- **Gevraagd in de chat**: je vroeg er in je eigen woorden om; het begin van je bericht staat tussen aanhalingstekens. Een citaat is alleen zichtbaar zolang die woorden nog in je bericht staan.
- **Opvolging, vanzelf verstuurd**, **Kleine fix, vanzelf gemerged**, **Nieuw privédocument, vanzelf gemaakt** of **Vooraf voorbereid, vanzelf**: dit kwam door een instelling van jou of een eigen regel van The Machine
- **Geen goedkeuring vastgelegd**: er is niets over vastgelegd. Het komt ook in onze [foutrapporten](error-reports.md), zodat we kunnen achterhalen welke stap is overgeslagen.

Bij stappen op het web zie je ook uitvoeringen van een to-do waarbij op een pagina is geklikt of getypt, inclusief wat die uitvoering toestond. Werk dat na het snoozen doorgaat, behoudt de toestemming die het vóór het snoozen had.

Oudere regels, van voordat dit werd vastgelegd, behouden hun eerdere tekst, zoals **Na je OK**.

## Filteren

Kies bovenaan de lijst een soort, zoals **Berichten** of **Fleet**. **Geweigerd of geblokkeerd** toont alleen wat niet is uitgevoerd en waarom. Met **Meer tonen** laad je oudere regels.

## Andere plekken

De chat bij een to-do vertelt nog steeds zijn eigen verhaal; vanuit Activiteit kun je ernaartoe. Bij Fleet zie je onder **Activiteit** dezelfde regels voor je Fleets en inzichten, met **Intrekken** bij een inzicht. Ga in Instellingen naar **Beveiliging** en open **Bekijk elke blik in Activiteit** om de inzages door ons team te bekijken.

Activiteit laat alleen zien wat er is gebeurd. Het verandert nooit wat The Machine mag doen.
