---
title: Intercom
area: connections
summary: Gesprekken met klanten in je Intercom-werkruimte. Hij antwoordt namens jou, maar pas nadat je het verstuurt.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 8b1935d7768bf2cc
---
## Wat hij leest

Gesprekken met klanten in je Intercom-werkruimte: de laatste 7 dagen wanneer je koppelt, en daarna nieuwe gesprekken zodra ze binnenkomen. Hij leest ook bij welke werkruimte en teamgenoot de login hoort. Als je team een gesprek is begonnen, leest hij ook naar welke klant het is gestuurd, zodat hij diens naam kan tonen.

## Wat hij kan doen

Met je eigen **Inloggen met Intercom** kan hij namens jou antwoorden in een gesprek, maar pas nadat je voor die specifieke tekst op **Versturen** drukt. Hij wijst nooit gesprekken toe, sluit ze niet, voegt geen tags toe en schrijft geen notities. Een Intercom die via je Fleet met je is gedeeld, kan alleen lezen.

## To-do's uit Intercom

Een to-do uit Intercom toont de klant. Met **Bericht lezen** open je het gesprek, met een link ernaartoe in Intercom. Bij elk bericht staat wie het heeft geschreven: de klant aan de ene kant, je team en de bot aan de andere. Dat geldt ook als een teamgenoot of campagne het gesprek is begonnen. Het antwoord wordt in dat gesprek verstuurd, tenzij je om een e-mail vraagt.

Alleen gesprekken die aan jou of nog aan niemand zijn toegewezen, worden to-do's. Zodra een teamgenoot een gesprek in Intercom oppakt, wordt de bijbehorende to-do automatisch gesloten, met **Ongedaan maken**. Bij een Intercom die met je is gedeeld, zijn jouw gesprekken de gesprekken die zijn toegewezen aan de teamgenoot namens wie je schrijft.

Een to-do uit Intercom wordt ook automatisch gesloten zodra iemand uit het team het gesprek in Intercom sluit, of erop antwoordt en de klant daarna niets meer schrijft, als de to-do alleen om een antwoord vroeg. Dat geldt ook als je net vóór de to-do antwoordde, voordat The Machine je antwoord had gelezen. Een notitie, snooze of antwoord van een bot telt nooit mee.

Als je Machine niet kan antwoorden in Intercom (omdat die alleen-lezen met je is gedeeld, antwoorden niet zijn ingeschakeld of de koppeling ontbreekt), wordt het concept in plaats daarvan per e-mail verstuurd. In de to-do staat waarom en wordt gevraagd **In plaats daarvan per e-mail versturen?** Wil je antwoorden in Intercom, tik dan op **Koppel je eigen Intercom** in de to-do en log in. De to-do wordt dan opnieuw aangemaakt als antwoord in Intercom. Er wordt niets verstuurd voordat je het verstuurt.

Je eigen Intercom en een Intercom die met je is gedeeld, lezen niet allebei dezelfde werkruimte: de gedeelde koppeling blijft inactief en de gesprekken worden elk één keer naar je eigen Intercom verplaatst.

## Koppelen

1. In het dashboard: **Koppelingen**, **Klanten**, Intercom. Of op de installatiepagina van een gehoste Machine op app.themachine.computer/setup: **Meer bronnen**, Intercom. Koppel je Machine op je eigen computer eerst aan je account.
2. Druk op **Inloggen met Intercom**.
3. Geef The Machine (gemaakt door Salesflare) toestemming in Intercom. Je keert terug naar waar je was.

Als je inlogt bij een andere werkruimte, wordt een tweede Intercom-account toegevoegd.

Heb je vóór december 2026 gekoppeld? Een gesprek dat je team is begonnen, toont mogelijk geen klant totdat je opnieuw inlogt. In dat geval vraagt een to-do je om één keer op **Opnieuw koppelen** te drukken. Daarna krijgen ook de gesprekken die al zijn binnengehaald de naam van de klant, een paar tegelijk.

Intercom telt altijd als werk, voor het bedrijf dat in de werkruimtenaam staat.

## Verwijderen

- In het dashboard: **Koppelingen**, open Intercom, **Details** en daarna **Ontkoppelen**. Hij stopt met lezen. Wat al is binnengehaald, blijft staan.
- Op een gehoste Machine kun je ook op **Verwijderen** naast Intercom op de installatiepagina drukken.

## Verwijderen uit Intercom

Open in Intercom **Instellingen**, **Apps**, **Geïnstalleerde apps** en verwijder The Machine.
