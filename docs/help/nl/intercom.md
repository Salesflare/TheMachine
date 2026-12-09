---
title: Intercom
area: connections
summary: Klantgesprekken in je Intercom-werkruimte. Je Machine antwoordt namens jou, maar pas nadat je het antwoord hebt verstuurd.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: f9a54fc30297158e
---
## Wat wordt gelezen

Klantgesprekken in je Intercom-werkruimte: de laatste 7 dagen op het moment dat je koppelt, en daarna nieuwe gesprekken zodra ze binnenkomen. Je Machine leest ook bij welke werkruimte en teamgenoot de login hoort. Gaat het om een gesprek dat je team is gestart, dan leest hij ook voor welke klant het is, zodat hij de naam van die klant kan tonen.

## Wat je ermee kunt doen

Met je eigen **Inloggen met Intercom** kan je Machine namens jou antwoorden in een gesprek, maar pas nadat je op **Versturen** hebt gedrukt voor die exacte tekst. Hij wijst nooit gesprekken toe, sluit ze niet, voegt geen tags toe en schrijft geen notities. Een Intercom die via je Fleet met je is gedeeld, kan alleen lezen.

## To-do's uit Intercom

Bij een to-do uit Intercom staat de klant. Met **Bericht lezen** open je het gesprek, met een link naar het gesprek in Intercom. Bij elk bericht staat wie het heeft geschreven: de klant aan de ene kant, en je team en de bot van je team aan de andere. Dat geldt ook als een teamgenoot of campagne het gesprek is gestart. Het antwoord wordt in dat gesprek verstuurd, tenzij je om een e-mail vraagt.

Alleen gesprekken die aan jou zijn toegewezen, of nog aan niemand, worden to-do's. Zodra een teamgenoot een gesprek oppakt in Intercom, wordt de to-do vanzelf gesloten. Je kunt dit ongedaan maken met **Ongedaan maken**. Bij een Intercom die met je is gedeeld, zijn jouw gesprekken de gesprekken die zijn toegewezen aan de teamgenoot namens wie je schrijft.

Een to-do uit Intercom wordt ook vanzelf gesloten zodra iemand uit het team het gesprek in Intercom sluit, of antwoordt en de klant daarna niets meer schrijft, als de to-do alleen om een antwoord vroeg. Dat geldt ook als je zelf antwoordde vlak voordat de to-do binnenkwam, voordat The Machine je antwoord had gelezen. Een notitie, snooze of antwoord van een bot telt nooit mee.

Als je Machine niet kan antwoorden in Intercom (omdat de gedeelde Intercom alleen-lezen is, antwoorden niet zijn ingeschakeld of de Intercom niet is gekoppeld), wordt het concept in plaats daarvan per e-mail klaargezet. In de to-do staat waarom en wordt gevraagd: **In plaats daarvan per e-mail versturen?** Wil je antwoorden in Intercom, tik dan in de to-do op **Koppel je eigen Intercom** en log in. Daarna wordt de to-do opnieuw aangemaakt als antwoord in Intercom. Er wordt niets verstuurd voordat je het verstuurt.

Je eigen Intercom en een Intercom die met je is gedeeld voor dezelfde werkruimte lezen niet allebei mee: de gedeelde Intercom blijft inactief en de gesprekken worden naar je eigen Intercom verplaatst, één keer per gesprek.

## Koppelen

1. In het dashboard: **Koppelingen**, **Klanten**, Intercom. Of op de installatiepagina van een gehoste Machine op app.themachine.computer/setup: **Meer bronnen**, Intercom. Koppel je Machine eerst aan je account als die op je eigen computer staat.
2. Druk op **Inloggen met Intercom**.
3. Geef The Machine (gemaakt door Salesflare) toestemming in Intercom. Je keert terug naar waar je begon.

Als je inlogt op een andere werkruimte, wordt er een tweede Intercom-account toegevoegd.

Vóór december 2026 gekoppeld? Bij een gesprek dat je team is gestart, wordt de klant mogelijk niet getoond totdat je opnieuw inlogt. Als dat gebeurt, vraagt een to-do je om één keer **Opnieuw koppelen**.

Intercom telt altijd als werk, voor het bedrijf dat in de naam van de werkruimte staat.

## Verwijderen

- In het dashboard: **Koppelingen**, open Intercom, **Details** en daarna **Ontkoppelen**. Je Machine leest dan niet meer mee. Wat al is binnengebracht, blijft staan.
- Op een gehoste Machine kun je ook op de installatiepagina op **Verwijderen** ernaast drukken.

## Verwijderen uit Intercom

Open in Intercom Instellingen, Apps en Geïnstalleerde apps en verwijder The Machine.
