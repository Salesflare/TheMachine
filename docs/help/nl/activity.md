---
title: Activiteit
area: settings
summary: Eén lijst met alles wat The Machine voor je heeft gedaan, nieuwste eerst: berichten, documenten, antwoorden in Fleet, inzichten, koppelingen en meer.
covers: settings:activity
code: activity_log.py, dashboard/settings-activity.js
order: 2
keywords: log, history, audit, what did it do, sent, refused, blocked
translated: a1d2f4138bada157
---
## Wat je ziet

Open **Instellingen** en dan **Activiteit**. Elke regel toont één ding dat The Machine heeft gedaan, per dag, nieuwste eerst:

- wat hij heeft gedaan en hoe het is afgelopen: verstuurd, geweigerd, mislukt of ongedaan gemaakt; bij een bericht dat [later wordt verstuurd](send-later.md) ook wanneer het is ingepland, gewijzigd of geannuleerd
- wanneer het gebeurde en welk account of welke app hij gebruikte, plus [wat dit mogelijk maakte](activity.md#what-allowed-it)
- een link naar de bijbehorende to-do, als die er is
- bij een AI die je hebt gekoppeld, zoals ChatGPT of Claude: de naam met **(gekoppelde AI)**, zodat je die kunt onderscheiden van The Machine zelf

Je ziet er berichten en antwoorden, wijzigingen aan documenten en agenda-items, stappen op het web, fixes die hij heeft gemerged, codeeragents, vragen en antwoorden in Fleet, inzichten die naar het team van The Machine zijn verstuurd, skills, Graph-imports, feiten die je hebt gevraagd je chat te vergeten (met **Ongedaan maken**), toegevoegde of verwijderde koppelingen en elke inzage door ons team via [Toegang voor support](get-support.md#support-access), ook als die is geweigerd.

## Wat dit mogelijk maakte

Bij elk bericht, elke wijziging aan een document of agenda-item, elke stap op het web en elke gemergede fix staat wat die actie op dat moment mogelijk maakte:

- **Goedgekeurd in de to-do** of **Goedgekeurd in Telegram**: je tikte op **Versturen**, **Bevestigen** of **Mergen**
- **Goedgekeurd met je stem**: je zei ja in Talk
- **Goedgekeurd met Siri**: je bevestigde bij Siri zelf, in de iPhone-app
- **‘Doe het’ getikt**: je tikte op Doe het bij de to-do
- **Gevraagd in de chat**: je vroeg er zelf om, met woorden. Het begin van je bericht staat tussen aanhalingstekens. Die tekst wordt alleen getoond zolang die woorden nog in je eigen bericht staan.
- **Opvolging, vanzelf verstuurd**, **Kleine fix, vanzelf gemerged**, **Nieuw privédocument, vanzelf gemaakt** of **Vooraf voorbereid, vanzelf**: een instelling van jou of een van de eigen regels van The Machine
- **Geen goedkeuring vastgelegd**: er is niets over vastgelegd. De actie komt ook in onze [foutrapporten](error-reports.md), zodat we kunnen vinden waar het misging.

Bij stappen op het web zie je ook welke uitvoering van een to-do op een pagina heeft geklikt of getypt, en wat die uitvoering mogelijk maakte. Werk dat na een snooze doorgaat, houdt de reden van vóór de snooze.

Oudere regels, van voordat dit werd vastgelegd, houden hun oude tekst, zoals **Na je OK**.

## Filteren

Kies bovenaan een soort in de lijst, zoals **Berichten** of **Fleet**. **Geweigerd of geblokkeerd** toont alleen wat niet is uitgevoerd en waarom. Met **Meer tonen** laad je oudere regels.

## Andere plekken

De chat van een to-do vertelt nog steeds zijn eigen verhaal; Activiteit linkt ernaartoe. Bij Fleet vind je onder **Activiteit** dezelfde regels voor je Fleet-omgevingen en inzichten, met **Intrekken** bij een inzicht. Ga in Instellingen naar **Beveiliging** en kies **Bekijk elke blik in Activiteit** om de inzages door ons team te openen.

Activiteit laat alleen zien wat er is gebeurd. Het verandert nooit wat The Machine mag doen.
