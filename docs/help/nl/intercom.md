---
title: Intercom
area: connections
summary: Klantgesprekken in je Intercom-werkruimte. Je Machine antwoordt pas namens jou nadat je het bericht hebt verstuurd.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 1d52ea0388eb30f0
---
## Wat wordt gelezen

Klantgesprekken in je Intercom-werkruimte: de afgelopen 7 dagen op het moment dat je koppelt, en daarna nieuwe gesprekken zodra ze binnenkomen. Ook wordt gelezen bij welke werkruimte en teamgenoot de login hoort. Als je team een gesprek is gestart, wordt ook gelezen naar welke klant het is gestuurd, zodat de naam van die klant wordt weergegeven.

## Wat je ermee kunt doen

Met je eigen **Inloggen met Intercom** kan je Machine namens jou antwoorden in een gesprek, maar alleen nadat je voor die specifieke tekst op **Versturen** drukt. Je Machine wijst nooit gesprekken toe, sluit ze niet, voegt geen tags toe en schrijft geen notities. Een Intercom-account dat via je Fleet met je is gedeeld, wordt alleen gelezen.

## To-do's uit Intercom

Een to-do uit Intercom toont de klant. Met **Bericht lezen** open je het gesprek, met een link naar het gesprek in Intercom. Bij elk bericht staat wie het heeft geschreven: de klant aan de ene kant, en je team en de bot aan de andere kant. Dat geldt ook als een teamgenoot of campagne het gesprek is gestart. Het antwoord wordt in dat gesprek verstuurd, tenzij je om een e-mail vraagt.

Alleen gesprekken die aan jou of nog aan niemand zijn toegewezen, worden to-do's. Zodra een teamgenoot een gesprek in Intercom oppakt, wordt de to-do automatisch gesloten. Je kunt dit ongedaan maken met **Ongedaan maken**. In een Intercom-account dat met je is gedeeld, zijn jouw gesprekken de gesprekken die zijn toegewezen aan de teamgenoot namens wie je schrijft.

Een Intercom-to-do wordt ook automatisch gesloten zodra iemand in je team het gesprek in Intercom sluit, of antwoordt en de klant daarna niets meer schrijft, als de to-do alleen om een antwoord vroeg. Dat geldt ook als je al antwoordde vlak voordat de to-do binnenkwam, voordat The Machine je antwoord had gelezen. Een notitie, snooze of antwoord van een bot telt niet.

Als je Machine niet kan antwoorden in Intercom (omdat het account alleen-lezen met je is gedeeld, antwoorden niet zijn ingeschakeld of het account niet is gekoppeld), wordt het concept in plaats daarvan per e-mail verstuurd. In de to-do staat waarom en wordt gevraagd **In plaats daarvan per e-mail versturen?**. Wil je antwoorden in Intercom, tik dan op **Koppel je eigen Intercom** in de to-do en log in. Daarna wordt de to-do opnieuw opgesteld als antwoord in Intercom. Er wordt niets verstuurd voordat je het verstuurt.

Je eigen Intercom-account en een account dat met je is gedeeld voor dezelfde werkruimte worden niet allebei gelezen: het gedeelde account wordt niet gebruikt en de gesprekken worden naar je eigen account verplaatst, elk één keer.

## Koppelen

1. Ga in het dashboard naar **Koppelingen**, **Klanten** en Intercom. Of ga op de installatiepagina van een gehoste Machine op app.themachine.computer/setup naar **Meer bronnen** en kies Intercom. Koppel de Machine op je eigen computer eerst aan je account.
2. Druk op **Inloggen met Intercom**.
3. Geef The Machine (gemaakt door Salesflare) toestemming in Intercom. Je keert terug naar waar je begon.

Als je inlogt op een andere werkruimte, wordt er een tweede Intercom-account toegevoegd.

Had je Intercom al gekoppeld vóór december 2026? Dan staat Intercom The Machine misschien nog niet toe om contactpersonen te lezen. Gesprekken die je team is gestart, tonen dan Onbekende afzender. Als dat gebeurt, staat dit in een to-do en wordt je gevraagd het account eenmalig **Opnieuw koppelen**. Dat geldt ook als je de koppeling met je team deelt. Daarna krijgen ook de gesprekken die al zijn binnengekomen de naam van de klant, een paar tegelijk.

Staat dit er nog steeds nadat je opnieuw hebt gekoppeld? Dan kun je in die werkruimte geen toestemming geven voor apps. Vraag een Intercom-beheerder die apps mag installeren om in te loggen.

Intercom wordt altijd als werk aangemerkt, voor het bedrijf dat in de naam van de werkruimte staat.

## Ontkoppelen

- Ga in het dashboard naar **Koppelingen**, open Intercom en kies **Details** en daarna **Ontkoppelen**. Intercom wordt dan niet meer gelezen. Wat al is binnengekomen, blijft staan.
- Op een gehoste Machine kun je ook op **Verwijderen** naast Intercom op de installatiepagina drukken.

## Verwijderen uit Intercom

Open in Intercom Instellingen, Apps en Geïnstalleerde apps, en verwijder The Machine.
