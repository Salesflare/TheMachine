---
title: Intercom
area: connections
summary: Klantgesprekken in je Intercom-werkruimte. The Machine antwoordt namens jou, maar pas nadat je het bericht hebt verstuurd.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 820cee3d0cd1a5e6
---
## Wat The Machine leest

Klantgesprekken in je Intercom-werkruimte: de afgelopen 7 dagen wanneer je koppelt, en daarna nieuwe gesprekken zodra ze binnenkomen. The Machine leest ook bij welke werkruimte en teamgenoot de login hoort. Als je team een gesprek is gestart, leest The Machine ook voor welke klant het bedoeld was, zodat de naam van die klant wordt weergegeven.

## Wat The Machine kan doen

Met je eigen **Inloggen met Intercom** kan The Machine namens jou antwoorden in een gesprek, maar pas nadat je voor die specifieke tekst op **Versturen** drukt. The Machine wijst nooit gesprekken toe en sluit ze niet, voegt geen tags toe en schrijft geen notities. Als je je eigen Intercom deelt met je Fleet, kun je blijven antwoorden. Een Intercom die met je is gedeeld via je Fleet kan alleen lezen.

## To-do's van Intercom

Bij een to-do van Intercom staat de klant. Met **Bericht lezen** open je het gesprek. In het menu **⋮** staat **Openen in Intercom**. Bij elk bericht staat wie het heeft geschreven: de klant aan de ene kant, je team en de bot van je team aan de andere. Dat geldt ook als een teamgenoot of campagne het gesprek is gestart. Je antwoord wordt in dat gesprek verstuurd, tenzij je om een e-mail vraagt.

Alleen gesprekken die aan jou zijn toegewezen, of nog aan niemand, worden to-do's. Zodra een teamgenoot een gesprek in Intercom oppakt, wordt de bijbehorende to-do automatisch gesloten, met **Ongedaan maken**. In een Intercom die met je is gedeeld, zijn jouw gesprekken de gesprekken die zijn toegewezen aan de teamgenoot namens wie je schrijft.

Een to-do van Intercom wordt ook automatisch gesloten zodra iemand uit je team het gesprek in Intercom sluit, of erop antwoordt en de klant daarna niets meer schrijft, als de to-do alleen vroeg om een antwoord. Dat geldt ook als je al antwoordde voordat de to-do binnenkwam, maar voordat The Machine je antwoord had gelezen. Een notitie, snooze of antwoord van een bot telt nooit mee.

Als je Machine niet kan antwoorden in Intercom (omdat de koppeling alleen-lezen met je is gedeeld, antwoorden niet zijn ingeschakeld of Intercom niet is gekoppeld), wordt het concept in plaats daarvan per e-mail verstuurd. In de to-do staat waarom en wordt gevraagd **In plaats daarvan per e-mail versturen?** Wil je antwoorden in Intercom, tik dan in de to-do op **Koppel je eigen Intercom** en log in. Daarna wordt de to-do opnieuw aangemaakt als antwoord in Intercom. Er wordt niets verstuurd voordat je het verstuurt.

Je eigen Intercom en een Intercom die met je is gedeeld, lezen niet allebei dezelfde werkruimte. De gedeelde koppeling blijft inactief en de gesprekken worden naar je eigen koppeling verplaatst, elk maar één keer.

## Koppelen

1. In het dashboard: **Koppelingen**, **Klanten**, Intercom. Of op de installatiepagina van een gehoste Machine op app.themachine.computer/setup: **Meer bronnen**, Intercom. Koppel de Machine op je eigen computer eerst aan je account.
2. Druk op **Inloggen met Intercom**.
3. Geef The Machine (gemaakt door Salesflare) toestemming in Intercom. Je komt terug op de plek waar je begon.

Als je inlogt bij een andere werkruimte, wordt een tweede Intercom-account toegevoegd.

Vóór december 2026 gekoppeld? Intercom laat The Machine mogelijk nog geen contactpersonen lezen. Daardoor staat er ‘Onbekende afzender’ bij een gesprek dat je team is gestart. In dat geval vraagt een to-do je om één keer op **Opnieuw koppelen** te drukken. Daarna wordt bij gesprekken die The Machine al heeft opgehaald ook de naam van de klant weergegeven, beetje bij beetje.

Staat die melding er nog steeds nadat je opnieuw hebt gekoppeld? Dan kun je in die werkruimte geen apps goedkeuren. Vraag een Intercom-beheerder die apps mag installeren om in te loggen.

Intercom telt altijd als werk, voor het bedrijf dat in de naam van de werkruimte staat.

## Delen met je Werk-Fleet

Open in **Fleet** je Werk-Fleet, ga naar **Gedeelde koppelingen** en kies **Intercom delen**. Controleer de namen en e-mailadressen en kies wie toegang krijgt. Druk op **Inloggen om te delen**, log in bij dezelfde werkruimte en keur **The Machine (Read Only)** goed. Je teamgenoten krijgen een aparte login waarmee ze alleen kunnen lezen. Met je eigen koppeling kun je blijven antwoorden. Als inloggen met alleen-lezen nog niet beschikbaar is, wordt het delen uitgesteld.

Deel je al je eigen login? Open dan Intercom in **Koppelingen** en kies **Overschakelen op alleen-lezen**. Je teamgenoten kunnen blijven lezen terwijl jij inlogt. Hun Machines vervangen de oude kopie zodra ze de volgende keer synchroniseren. Wil je een oude kopie buiten The Machine intrekken, verwijder dan **The Machine** in Intercom en koppel je eigen account opnieuw om antwoorden weer in te schakelen.

Wanneer iemand vertrekt of je stopt met delen, verwijdert diens Machine de gedeelde kopie. Wil je een login met alleen-lezen in Intercom intrekken, ga dan naar **Instellingen**, **Apps**, **Geïnstalleerde apps** en verwijder **The Machine (Read Only)**. Je kunt zelf blijven antwoorden. Deel je nog steeds, log dan opnieuw in zodat je teamgenoten kunnen blijven lezen.

Heb je een token gedeeld dat je in de CLI hebt geplakt? Vervang dat dan door een token van een speciale app met alleen-lezenrechten wanneer iemand vertrekt. Trek het oude token in Intercom in.

## Verwijderen

- In het dashboard: **Koppelingen**, open Intercom en kies **Details** en daarna **Ontkoppelen**. The Machine leest dan geen gesprekken meer. Wat al is opgehaald, blijft staan.
- Op een gehoste Machine kun je ook op de installatiepagina naast Intercom op **Verwijderen** drukken.

## Verwijderen uit Intercom

Open in Intercom Instellingen, Apps en Geïnstalleerde apps en verwijder The Machine.
