---
title: Intercom
area: connections
summary: Klantgesprekken in je Intercom-werkruimte. Intercom antwoordt pas nadat je zelf op Versturen drukt.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 32c0d9170bd3d466
---
## Wat Intercom leest

Klantgesprekken in je Intercom-werkruimte: de afgelopen 7 dagen op het moment dat je koppelt, en daarna nieuwe gesprekken zodra ze binnenkomen. Intercom leest ook bij welke werkruimte en teamgenoot de login hoort. Voor een gesprek dat je team is gestart, leest Intercom ook naar welke klant het is gestuurd, zodat de naam van die klant wordt getoond.

In de inbox en de berichtweergave blijft ruimte tussen alinea's in elk bericht, ook bij een alleen-lezen koppeling die met je is gedeeld. Enkele regeleinden blijven enkele regeleinden. Oudere gesprekken krijgen hun oorspronkelijke witruimte terug zodra ze via een gewone synchronisatie binnenkomen.

## Wat Intercom kan doen

Met je eigen **Inloggen met Intercom** kan Intercom antwoorden in een gesprek namens jou, maar pas nadat je op **Versturen** hebt gedrukt bij die specifieke tekst. Intercom wijst niets toe, sluit niets, voegt geen tags toe en schrijft geen notities. Als je je eigen Intercom met je Fleet deelt, blijven je antwoorden werken. Een Intercom die via je Fleet met je is gedeeld, kan alleen lezen.

Deze koppeling ondersteunt geen reacties op berichten.

## To-do's uit Intercom

Bij een to-do uit Intercom staat de klant. Met **Bericht lezen** open je het gesprek. In het menu **⋮** staat **Openen in Intercom**. Elk bericht staat onder de naam van de afzender: de klant aan de ene kant, en je team en de bot aan de andere. Dat geldt ook als een teamgenoot of een campagne het gesprek is gestart. Het antwoord wordt in dat gesprek verstuurd, tenzij je om een e-mail vraagt.

Een gesprek in een gedeelde supportinbox blijft bij het team, tenzij het aan jou is toegewezen, om jou vraagt of een teamgenoot het aan je overdraagt. Als een teamgenoot het gesprek in Intercom oppakt, wordt de to-do vanzelf gesloten. Je kunt dat ongedaan maken met **Ongedaan maken**. Bij een Intercom die met je is gedeeld, zijn jouw gesprekken de gesprekken die zijn toegewezen aan de teamgenoot namens wie je schrijft.

Een to-do uit Intercom wordt ook vanzelf gesloten zodra iemand uit het team het gesprek in Intercom sluit, of antwoordt terwijl de klant daarna niets meer heeft geschreven, als de to-do alleen om een antwoord vroeg. Dat geldt ook als je net vóór de to-do antwoordde, voordat The Machine je antwoord had gelezen. Een notitie, een snooze of een antwoord van een bot telt niet.

Als je Machine niet in Intercom kan antwoorden (de koppeling is alleen-lezen met je gedeeld, antwoorden zijn niet ingeschakeld of de koppeling is verbroken), wordt het concept in plaats daarvan per e-mail verstuurd. In de to-do staat waarom en wordt gevraagd **In plaats daarvan per e-mail versturen?** Als je in Intercom wilt antwoorden, tik je in de to-do op **Koppel je eigen Intercom** en log je in. De to-do wordt dan opnieuw aangemaakt als antwoord in Intercom. Er wordt niets verstuurd voordat je zelf op Versturen drukt.

Je eigen Intercom en een Intercom die met je is gedeeld, lezen niet allebei dezelfde werkruimte: de gedeelde koppeling wacht, en de gesprekken worden naar je eigen koppeling verplaatst, elk maar één keer.

## Koppelen

1. In het dashboard: **Koppelingen**, **Klanten**, Intercom. Of op de installatiepagina van een gehoste Machine via app.themachine.computer/setup: **Meer bronnen**, Intercom. Koppel op je eigen computer eerst je account.
2. Druk op **Inloggen met Intercom**.
3. Geef The Machine (gemaakt door Salesflare) toestemming in Intercom. Je keert terug naar waar je begon.

Als je inlogt op een andere werkruimte, wordt een tweede Intercom-account toegevoegd.

Heb je vóór december 2026 gekoppeld? Intercom staat The Machine mogelijk nog niet toe om contacten te lezen. Gesprekken die door je team zijn gestart, tonen dan Onbekende afzender. In dat geval vraagt een to-do je één keer om **Opnieuw koppelen**. Daarna krijgen de gesprekken die al zijn binnengehaald ook de naam van de klant, beetje bij beetje.

Staat die melding er nog steeds na het opnieuw koppelen? Dan kun je in die werkruimte geen toestemming geven voor apps. Vraag een Intercom-beheerder die apps kan installeren om in te loggen.

Intercom telt altijd als werk, voor het bedrijf dat bij de naam van de werkruimte hoort.

## Delen met je Werk-Fleet

Open in **Fleet** je Werk-Fleet, ga naar **Gedeelde koppelingen** en kies **Intercom delen**. Controleer de namen en e-mailadressen en kies wie toegang krijgt. Druk op **Inloggen om te delen**, log in op dezelfde werkruimte en geef **The Machine (Read Only)** toestemming. Teamgenoten krijgen een aparte login waarmee ze alleen kunnen lezen. Je eigen koppeling kan nog steeds antwoorden versturen. Als inloggen met alleen-lezen nog niet beschikbaar is, wordt het delen uitgesteld.

Deel je al je eigen login? Open dan Intercom bij **Koppelingen** en kies **Overschakelen op alleen-lezen**. Teamgenoten kunnen blijven lezen terwijl je inlogt. Hun Machines vervangen de oude kopie bij de volgende synchronisatie. Wil je een oude kopie buiten The Machine intrekken? Verwijder dan **The Machine** in Intercom en koppel je eigen account opnieuw om antwoorden weer in te schakelen.

Als iemand vertrekt of je stopt met delen, verwijdert diens Machine de gedeelde kopie. Als je een login voor alleen-lezen in Intercom wilt intrekken, ga je naar **Instellingen**, **Apps**, **Geïnstalleerde apps** en verwijder je **The Machine (Read Only)**. Je eigen antwoorden blijven werken. Deel je nog steeds? Log dan opnieuw in, zodat teamgenoten kunnen blijven lezen.

Als je een token hebt gedeeld dat je in de CLI hebt geplakt, vervang die dan door een token van een aparte app voor alleen-lezen wanneer iemand vertrekt. Trek de oude token in Intercom in.

## De koppeling verwijderen

- In het dashboard: ga naar **Koppelingen**, open Intercom, kies **Details** en daarna **Ontkoppelen**. Intercom stopt met lezen. Alles wat al is binnengehaald, blijft staan.
- Op een gehoste Machine kun je ook **Verwijderen** ernaast kiezen op je installatiepagina.

## Intercom verwijderen

Open in Intercom Instellingen, Apps en Geïnstalleerde apps en verwijder The Machine.
