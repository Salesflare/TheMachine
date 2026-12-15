---
title: Intercom
area: connections
summary: Klantgesprekken in je Intercom-werkruimte. Hij antwoordt namens jou, maar pas nadat je het bericht verstuurt.
covers: connector:intercom
code: connectors/intercom.py, intercom_send.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: f20834e97e4f9f49
---
## Wat The Machine leest

Klantgesprekken in je Intercom-werkruimte: de afgelopen 7 dagen wanneer je koppelt, en daarna nieuwe gesprekken zodra ze binnenkomen. The Machine leest ook bij welke werkruimte en teamgenoot de login hoort. Als je team een gesprek is gestart, leest hij ook naar welke klant het is gestuurd, zodat hij diens naam kan tonen.

In de inbox en de berichtenweergave blijft ruimte tussen alinea's in elke tekstballon, ook bij een alleen-lezen koppeling die met je is gedeeld. Enkele regeleinden blijven behouden. Oudere gesprekken krijgen hun witruimte terug zodra ze via een gewone synchronisatie binnenkomen.

## Wat The Machine kan doen

Met je eigen **Inloggen met Intercom** kan The Machine in een gesprek namens jou antwoorden, maar alleen nadat je voor die specifieke tekst op **Versturen** drukt. Hij wijst niets toe, sluit niets af, voegt geen tags toe en schrijft geen notities. Als je je eigen Intercom deelt met je Fleet, blijven je antwoorden behouden. Een Intercom die via je Fleet met je is gedeeld, kan alleen lezen.

Bestanden in het concept worden samen met het antwoord in hetzelfde gesprek verstuurd: maximaal 10 bestanden, met een totale grootte van 18 MB. Open ze vanuit de to-do voordat je verstuurt. Als Intercom een bestand weigert, staat dat in de to-do en wordt er niets verstuurd.

Deze koppeling ondersteunt geen reacties op berichten.

## To-do's van Intercom

In een to-do van Intercom staat de klant. Met **Bericht lezen** open je het gesprek. In het menu **⋮** staat **Openen in Intercom**. Elk bericht staat onder de naam van de schrijver: de klant aan de ene kant, en je team en de bot aan de andere. Dat geldt ook als een teamgenoot of campagne het gesprek is gestart. Het antwoord wordt in dat gesprek verstuurd, samen met de bestanden, tenzij je duidelijk om een ander kanaal vraagt.

Een gesprek in een gedeelde supportinbox blijft bij het team, tenzij het aan jou is toegewezen, om jou vraagt of een teamgenoot het aan je overdraagt. Wanneer een teamgenoot een gesprek oppakt in Intercom, wordt de bijbehorende to-do automatisch gesloten, met **Ongedaan maken**. Bij een Intercom die met je is gedeeld, zijn jouw gesprekken de gesprekken die zijn toegewezen aan de teamgenoot namens wie je schrijft.

Een to-do van Intercom wordt ook automatisch gesloten zodra iemand in het team het gesprek in Intercom sluit, of antwoordt terwijl de klant sindsdien niets meer heeft geschreven, als de to-do alleen om een antwoord vroeg. Dat geldt ook als je zelf al antwoordde voordat de to-do binnenkwam, dus voordat The Machine je antwoord had gelezen. Een notitie, snooze of antwoord van een bot telt nooit mee.

Wanneer je Machine niet kan antwoorden in Intercom (omdat de koppeling alleen-lezen met je is gedeeld, antwoorden niet zijn ingeschakeld of de koppeling ontbreekt), wordt het concept in plaats daarvan per e-mail verstuurd. In de to-do staat waarom en wordt gevraagd: **In plaats daarvan per e-mail versturen?** Tik op **Koppel je eigen Intercom** in de to-do en log in om in Intercom te antwoorden. De to-do wordt dan opnieuw aangemaakt als antwoord in Intercom. Er wordt niets verstuurd voordat je het verstuurt.

Je eigen Intercom en een Intercom die voor dezelfde werkruimte met je is gedeeld, lezen niet allebei mee: de gedeelde koppeling blijft inactief en de gesprekken worden naar je eigen koppeling verplaatst, elk maar één keer.

## Koppelen

1. Ga in het dashboard naar **Koppelingen**, **Klanten** en Intercom. Of ga op de installatiepagina van een gehoste Machine op app.themachine.computer/setup naar **Meer bronnen** en Intercom. Koppel op je eigen computer eerst je account.
2. Druk op **Inloggen met Intercom**.
3. Geef The Machine (gemaakt door Salesflare) toestemming in Intercom. Daarna keer je terug naar waar je begon.

Als je inlogt op een andere werkruimte, wordt er een tweede Intercom-account toegevoegd.

Heb je vóór december 2026 gekoppeld? Dan kan het zijn dat Intercom The Machine nog geen toestemming geeft om contacten te lezen. Gesprekken die je team is gestart, tonen dan Onbekende afzender. In dat geval vraagt een to-do je om één keer **Opnieuw koppelen**. Daarna krijgen ook de gesprekken die al zijn binnengehaald de naam van de klant, een paar tegelijk.

Staat dit er nog steeds nadat je opnieuw hebt gekoppeld? Dan kun je in die werkruimte geen apps goedkeuren. Vraag een Intercom-beheerder die apps kan installeren om in te loggen.

Intercom telt altijd als werk, voor het bedrijf dat bij de naam van de werkruimte hoort.

## Delen met je Work Fleet

Open in **Fleet** je Work Fleet, ga naar **Gedeelde koppelingen** en kies **Intercom delen**. Controleer de namen en e-mailadressen en selecteer wie toegang krijgt. Druk op **Inloggen om te delen**, log in op dezelfde werkruimte en keur **The Machine (Read Only)** goed. Teamgenoten krijgen een aparte login waarmee ze alleen kunnen lezen. Je eigen koppeling kan nog steeds antwoorden. Als inloggen met alleen-lezen nog niet beschikbaar is, wordt het delen uitgesteld.

Deel je je eigen login al? Open Intercom onder **Koppelingen** en kies **Overschakelen op alleen-lezen**. Teamgenoten kunnen blijven lezen terwijl je inlogt. Hun Machines vervangen de oude kopie bij de volgende synchronisatie. Als je een oude kopie buiten The Machine wilt intrekken, verwijder dan **The Machine** in Intercom en koppel je eigen koppeling opnieuw om antwoorden te herstellen.

Wanneer iemand vertrekt of je stopt met delen, verwijdert diens Machine de gedeelde kopie. Als je een login met alleen-lezen wilt intrekken in Intercom, ga je naar **Instellingen**, **Apps**, **Geïnstalleerde apps** en verwijder je **The Machine (Read Only)**. Je eigen antwoorden blijven werken. Deel je nog steeds? Log dan opnieuw in, zodat teamgenoten kunnen blijven lezen.

Heb je een token gedeeld dat je in de CLI hebt geplakt? Vervang het dan door een token van een aparte app met alleen-lezen zodra iemand vertrekt. Trek het oude token in Intercom in.

## Verwijderen

- Ga in het dashboard naar **Koppelingen**, open Intercom en kies **Details** en daarna **Ontkoppelen**. The Machine leest dan niet meer mee. Wat hij al heeft binnengehaald, blijft behouden.
- Op een gehoste Machine kun je ook op de installatiepagina op **Verwijderen** ernaast drukken.

## Verwijderen in Intercom

Open in Intercom **Instellingen**, **Apps**, **Geïnstalleerde apps** en verwijder **The Machine**.
