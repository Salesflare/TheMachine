---
title: Intercom
area: connections
summary: Klantgesprekken in je Intercom-werkruimte. Intercom antwoordt namens jou, maar pas nadat je het bericht hebt verstuurd.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: c7f4718f3633acbf
---
## Wat Intercom leest

Klantgesprekken in je Intercom-werkruimte: de laatste 7 dagen op het moment dat je koppelt, en daarna nieuwe gesprekken zodra ze binnenkomen. Intercom leest ook bij welke werkruimte en teamgenoot de login hoort. Als je team een gesprek is gestart, leest Intercom ook naar welke klant het is gestuurd, zodat de naam van die klant wordt getoond.

In het Postvak IN en in de berichtenweergave staat ruimte tussen de alinea's in elke chatballon, ook bij een alleen-lezenkoppeling die met je is gedeeld. Enkele regeleinden blijven behouden. Oudere gesprekken krijgen hun oorspronkelijke regelafstand terug bij een gewone synchronisatie.

## Wat Intercom kan doen

Met je eigen **Inloggen met Intercom** kan Intercom namens jou antwoorden in een gesprek, maar pas nadat je op **Versturen** hebt gedrukt voor die specifieke tekst. Intercom wijst nooit gesprekken toe, sluit ze niet, voegt geen tags toe en schrijft geen notities. Als je je eigen Intercom deelt met je Fleet, blijven je antwoorden werken. Een Intercom die via je Fleet met je is gedeeld, kan alleen lezen.

Deze koppeling ondersteunt geen reacties op berichten.

## To-do's van Intercom

Bij een to-do van Intercom staat de klant. Met **Bericht lezen** open je het gesprek. In het menu **⋮** vind je **Openen in Intercom**. Elk bericht staat onder de naam van de schrijver: de klant aan de ene kant, je team en de bot aan de andere kant. Dat geldt ook als een teamgenoot of campagne het gesprek is gestart. Je antwoord wordt in dat gesprek verstuurd, tenzij je om een e-mail vraagt.

Alleen gesprekken die aan jou zijn toegewezen, of nog aan niemand, worden to-do's. Als een teamgenoot een gesprek in Intercom oppakt, wordt de bijbehorende to-do automatisch gesloten. Je kunt dit ongedaan maken met **Ongedaan maken**. Bij een Intercom die met je is gedeeld, zijn jouw gesprekken de gesprekken die zijn toegewezen aan de teamgenoot namens wie je schrijft.

Een to-do van Intercom wordt ook automatisch gesloten als iemand uit je team het gesprek in Intercom sluit, of antwoordt en de klant daarna niets meer heeft geschreven, als de to-do alleen om een antwoord vroeg. Dat geldt ook als je antwoordde vlak voordat de to-do binnenkwam, voordat The Machine je antwoord had gelezen. Een notitie, een snooze of een antwoord van een bot telt niet mee.

Als je Machine niet kan antwoorden in Intercom (omdat de koppeling alleen-lezen is, antwoorden niet zijn ingeschakeld of Intercom niet is gekoppeld), wordt het concept in plaats daarvan per e-mail verstuurd. In de to-do staat waarom en wordt gevraagd: **In plaats daarvan per e-mail versturen?** Tik op de to-do op **Koppel je eigen Intercom** en log in om in Intercom te antwoorden. De to-do wordt dan opnieuw aangemaakt als antwoord in Intercom. Er wordt niets verstuurd voordat je het verstuurt.

Je eigen Intercom en een Intercom die voor dezelfde werkruimte met je is gedeeld, lezen niet allebei mee. De gedeelde Intercom blijft inactief en de gesprekken worden naar je eigen Intercom verplaatst, elk één keer.

## Intercom koppelen

1. In het dashboard: **Koppelingen**, **Klanten**, Intercom. Of op de installatiepagina van een gehoste Machine op app.themachine.computer/setup: **Meer bronnen**, Intercom. Koppel op je eigen computer eerst je account.
2. Druk op **Inloggen met Intercom**.
3. Geef The Machine, gemaakt door Salesflare, toestemming in Intercom. Je keert terug naar waar je begon.

Als je inlogt bij een andere werkruimte, wordt een tweede Intercom-account toegevoegd.

Vóór december 2026 gekoppeld? Intercom staat The Machine mogelijk nog niet toe om contacten te lezen. Daardoor staat er Onbekende afzender bij een gesprek dat door je team is gestart. In dat geval vraagt een to-do je om één keer op **Opnieuw koppelen** te drukken. Daarna worden ook de namen van klanten toegevoegd aan gesprekken die al zijn opgehaald, beetje bij beetje.

Staat dit er nog steeds nadat je opnieuw hebt gekoppeld? Dan kun je in die werkruimte geen apps goedkeuren. Vraag een Intercom-beheerder die apps kan installeren om in te loggen.

Intercom wordt altijd als werk gezien, voor het bedrijf dat bij de naam van de werkruimte hoort.

## Delen met je Werk-Fleet

Open in **Fleet** je Werk-Fleet, ga naar **Gedeelde koppelingen** en kies **Intercom delen**. Controleer de namen en e-mailadressen en kies wie toegang krijgt. Druk op **Inloggen om te delen**, log in bij dezelfde werkruimte en keur **The Machine (Read Only)** goed. Teamgenoten krijgen een aparte login waarmee ze alleen kunnen lezen. Je eigen koppeling kan nog steeds antwoorden. Als inloggen met alleen-lezen-toegang nog niet beschikbaar is, wordt het delen uitgesteld.

Deel je al je eigen login? Open dan in **Koppelingen** Intercom en kies **Overschakelen op alleen-lezen**. Teamgenoten kunnen blijven lezen terwijl jij inlogt. Hun Machines vervangen de oude kopie zodra ze de volgende keer synchroniseren. Wil je een oude kopie buiten The Machine intrekken? Verwijder dan **The Machine** in Intercom en koppel je eigen account opnieuw om antwoorden te herstellen.

Als iemand vertrekt of je stopt met delen, verwijdert diens Machine de gedeelde kopie. Wil je een login met alleen-lezen-toegang in Intercom intrekken? Ga dan naar **Instellingen**, **Apps**, **Geïnstalleerde apps** en verwijder **The Machine (Read Only)**. Je eigen antwoorden blijven werken. Deel je nog steeds? Log dan opnieuw in, zodat teamgenoten kunnen blijven lezen.

Heb je een token gedeeld dat je in de CLI hebt geplakt? Vervang dit dan door een token van een aparte alleen-lezen-app wanneer iemand vertrekt. Trek het oude token in Intercom in.

## Intercom verwijderen

- In het dashboard: **Koppelingen**, open Intercom, **Details** en daarna **Ontkoppelen**. Intercom wordt niet meer gelezen. Wat al is opgehaald, blijft staan.
- Op een gehoste Machine kun je Intercom ook verwijderen met **Verwijderen** naast de koppeling op je installatiepagina.

## Intercom verwijderen

Open in Intercom Settings, Apps, Installed apps en verwijder The Machine.
