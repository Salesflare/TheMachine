---
title: Intercom
area: connections
summary: Klantgesprekken in je Intercom-workspace. Hij antwoordt namens jou, maar pas nadat je het bericht verstuurt.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 964a0a9b33dd3561
---
## Wat hij leest

Klantgesprekken in je Intercom-workspace: de laatste 7 dagen wanneer je koppelt, en daarna nieuwe gesprekken zodra ze binnenkomen. Hij leest ook bij welke workspace en teamgenoot de login hoort. Als je team een gesprek is gestart, leest hij ook naar welke klant het is gestuurd, zodat hij diens naam kan tonen.

## Wat hij kan doen

Met je eigen **Inloggen met Intercom** kan hij namens jou antwoorden in een gesprek, maar pas nadat je op **Versturen** hebt gedrukt bij die specifieke tekst. Hij wijst nooit gesprekken toe, sluit ze niet, voegt geen tags toe en schrijft geen notities. Een Intercom-account dat via je Fleet met je is gedeeld, wordt alleen uitgelezen.

## To-do's van Intercom

Bij een to-do van Intercom staat de klant. Met **Bericht lezen** open je het gesprek. In het menu **⋮** staat **Openen in Intercom**. Elk bericht staat onder de naam van de schrijver: de klant aan de ene kant, je team en de bot aan de andere. Dat geldt ook als een teamgenoot of campagne het gesprek is gestart. Het antwoord wordt in dat gesprek verstuurd, tenzij je om een e-mail vraagt.

Alleen gesprekken die aan jou of nog aan niemand zijn toegewezen, worden to-do's. Zodra een teamgenoot een gesprek oppakt in Intercom, wordt de to-do automatisch gesloten. Je kunt dat ongedaan maken met **Ongedaan maken**. Bij een Intercom-account dat met je is gedeeld, zijn jouw gesprekken de gesprekken die zijn toegewezen aan de teamgenoot namens wie je schrijft.

Een to-do van Intercom wordt ook automatisch gesloten zodra iemand in het team het gesprek in Intercom sluit, of erop antwoordt en de klant daarna niets meer schrijft, als de to-do alleen om een antwoord vroeg. Dat geldt ook als je antwoordde vlak voordat de to-do binnenkwam, nog voordat The Machine je antwoord had gelezen. Een notitie, een snooze of een antwoord van een bot telt nooit mee.

Als je Machine niet kan antwoorden in Intercom (het account is alleen met je gedeeld om te lezen, antwoorden zijn niet ingeschakeld of het account is niet gekoppeld), wordt het concept in plaats daarvan per e-mail verstuurd. In de to-do staat waarom en wordt gevraagd: **In plaats daarvan per e-mail versturen?** Wil je antwoorden in Intercom, tik dan op **Koppel je eigen Intercom** in de to-do en log in. De to-do wordt dan opnieuw aangemaakt als antwoord in Intercom. Er wordt niets verstuurd voordat je het bericht verstuurt.

Je eigen Intercom-account en een account dat met je is gedeeld voor dezelfde workspace lezen niet allebei mee. Het gedeelde account blijft inactief en de gesprekken worden naar je eigen account verplaatst, elk één keer.

## Koppelen

1. Ga in het dashboard naar **Koppelingen**, **Klanten**, Intercom. Op de installatiepagina van een gehoste Machine op app.themachine.computer/setup ga je naar **Meer bronnen**, Intercom. Gebruik je je eigen computer, koppel die dan eerst aan je account.
2. Druk op **Inloggen met Intercom**.
3. Geef The Machine (gemaakt door Salesflare) toestemming in Intercom. Je komt terug op de plek waar je begon.

Als je inlogt bij een andere workspace, wordt er een tweede Intercom-account toegevoegd.

Al gekoppeld vóór december 2026? Intercom laat The Machine mogelijk nog geen contacten lezen. Daardoor staat bij een gesprek dat je team is gestart Onbekende afzender. Als dat gebeurt, staat dat in een to-do en wordt je gevraagd om het account één keer **Opnieuw koppelen**. Dat geldt ook als je de koppeling met je team deelt. Daarna krijgen ook de gesprekken die al zijn binnengekomen de naam van de klant, beetje bij beetje.

Staat dit er nog steeds nadat je opnieuw hebt gekoppeld? Dan kun je geen toestemming geven voor apps in die workspace. Vraag een Intercom-beheerder die apps kan installeren om in te loggen.

Intercom wordt altijd als werk geteld, voor het bedrijf dat in de naam van de workspace staat.

## Verwijderen

- Ga in het dashboard naar **Koppelingen**, open Intercom en kies **Details**. Kies daarna **Ontkoppelen**. Hij leest dan geen gesprekken meer. Wat hij al heeft binnengehaald, blijft staan.
- Op een gehoste Machine kun je ook op **Verwijderen** naast Intercom tikken op de installatiepagina.

## Verwijderen in Intercom

Open in Intercom **Instellingen**, **Apps**, **Geïnstalleerde apps** en verwijder The Machine.
