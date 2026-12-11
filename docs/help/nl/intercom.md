---
title: Intercom
area: connections
summary: Klantgesprekken in je Intercom-werkruimte. The Machine antwoordt pas nadat je het bericht verstuurt, uit jouw naam.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 5d948a157a78c1b0
---
## Wat The Machine leest

Klantgesprekken in je Intercom-werkruimte: de laatste 7 dagen wanneer je koppelt, en daarna nieuwe gesprekken zodra ze binnenkomen. The Machine leest ook bij welke werkruimte en teamgenoot de login hoort. Bij een gesprek dat je team is gestart, leest hij ook naar welke klant het is gestuurd, zodat de naam van die klant wordt weergegeven.

In de inbox en de berichtenweergave blijft ruimte tussen alinea's in elke chatballon, ook bij een verbinding met alleen-lezen toegang die met je is gedeeld. Enkele regeleinden blijven behouden. Oudere gesprekken krijgen hun witruimte terug zodra ze via een gewone synchronisatie binnenkomen.

## Wat The Machine kan doen

Met je eigen **Inloggen met Intercom** kan The Machine in een gesprek namens jou antwoorden, maar alleen nadat je voor die exacte tekst op **Versturen** drukt. Hij wijst niets toe, sluit niets, voegt geen tags toe en schrijft geen notities. Als je je eigen Intercom met je Fleet deelt, blijven je antwoorden mogelijk. Een Intercom die via je Fleet met je is gedeeld, kan alleen lezen.

## To-do's uit Intercom

Bij een to-do uit Intercom staat de klant. Met **Bericht lezen** open je het gesprek. In het menu **⋮** staat ook **Openen in Intercom**. Elk bericht staat onder de naam van de schrijver: de klant aan de ene kant, en je team en de bot aan de andere kant. Dat geldt ook als een teamgenoot of campagne het gesprek is gestart. Het antwoord wordt in dat gesprek verstuurd, tenzij je om een e-mail vraagt.

Alleen gesprekken die aan jou zijn toegewezen of nog aan niemand zijn toegewezen, worden to-do's. Als een teamgenoot een gesprek in Intercom oppakt, wordt de to-do automatisch gesloten. Je kunt dat ongedaan maken met **Ongedaan maken**. Bij een Intercom die met je is gedeeld, zijn jouw gesprekken de gesprekken die zijn toegewezen aan de teamgenoot namens wie je schrijft.

Een to-do uit Intercom wordt ook automatisch gesloten zodra iemand uit het team het gesprek in Intercom sluit, of erop antwoordt en de klant daarna niets meer schrijft, als de to-do alleen om een antwoord vroeg. Dat geldt ook als je net vóór de to-do antwoordde, voordat The Machine je antwoord had gelezen. Een notitie, snooze of antwoord van een bot telt niet mee.

Als je Machine niet via Intercom kan antwoorden (omdat de Intercom alleen-lezen met je is gedeeld, antwoorden niet zijn ingeschakeld of de Intercom niet is gekoppeld), wordt het concept in plaats daarvan klaargezet voor e-mail. In de to-do staat waarom en wordt gevraagd **In plaats daarvan per e-mail versturen?**. Wil je via Intercom antwoorden, tik dan in de to-do op **Koppel je eigen Intercom** en log in. De to-do wordt dan opnieuw aangemaakt als antwoord in Intercom. Er wordt niets verstuurd voordat je het verstuurt.

Je eigen Intercom en een Intercom die voor dezelfde werkruimte met je is gedeeld, lezen niet allebei mee. De gedeelde verbinding wordt gepauzeerd en de gesprekken komen één keer bij je eigen Intercom terecht.

## Koppelen

1. In het dashboard: **Koppelingen**, **Klanten**, Intercom. Of op de installatiepagina van een gehoste Machine op app.themachine.computer/setup: **Meer bronnen**, Intercom. Koppel je Machine op je eigen computer eerst aan je account.
2. Druk op **Inloggen met Intercom**.
3. Geef The Machine (gemaakt door Salesflare) toestemming in Intercom. Je keert terug naar de plek waar je begon.

Als je inlogt op een andere werkruimte, wordt een tweede Intercom-account toegevoegd.

Heb je vóór december 2026 gekoppeld? Intercom laat The Machine misschien nog geen contactpersonen lezen. Daardoor wordt bij een gesprek dat je team is gestart ‘Onbekende afzender’ weergegeven. In dat geval vraagt een to-do je om één keer **Opnieuw koppelen**. Daarna wordt ook bij de gesprekken die al zijn binnengekomen de naam van de klant weergegeven, een paar gesprekken tegelijk.

Staat die melding er nog steeds nadat je opnieuw hebt gekoppeld? Dan kun je geen apps in die werkruimte goedkeuren. Vraag een Intercom-beheerder die apps kan installeren om in te loggen.

Intercom telt altijd als werk, voor het bedrijf dat in de naam van de werkruimte staat.

## Delen met je Werk-Fleet

Open in **Fleet** je Werk-Fleet, ga naar **Gedeelde koppelingen** en kies **Intercom delen**. Controleer de namen en e-mailadressen en kies wie toegang krijgt. Druk op **Inloggen om te delen**, log in op dezelfde werkruimte en keur **The Machine (Read Only)** goed. Teamgenoten krijgen een aparte login waarmee ze alleen kunnen lezen. Met je eigen verbinding kun je nog steeds antwoorden. Als inloggen met alleen-lezen toegang nog niet beschikbaar is, wordt het delen uitgesteld.

Deel je al je eigen login? Open dan Intercom bij **Koppelingen** en kies **Overschakelen op alleen-lezen**. Teamgenoten kunnen blijven lezen terwijl jij inlogt. Hun Machines vervangen de oude kopie bij de volgende synchronisatie. Wil je een oude kopie buiten The Machine intrekken, verwijder dan **The Machine** in Intercom en koppel je eigen verbinding opnieuw om antwoorden weer in te schakelen.

Als iemand vertrekt of je het delen stopzet, verwijdert diens Machine de gedeelde kopie. Wil je een login met alleen-lezen toegang in Intercom intrekken, ga dan naar **Instellingen**, **Apps**, **Geïnstalleerde apps** en verwijder **The Machine (Read Only)**. Je eigen antwoorden blijven werken. Deel je nog steeds, log dan opnieuw in zodat teamgenoten kunnen blijven lezen.

Heb je een token gedeeld dat je in de CLI hebt geplakt? Vervang het dan door een token van een speciale app met alleen-lezen toegang wanneer iemand vertrekt. Trek het oude token in Intercom in.

## Verwijderen

- In het dashboard: ga naar **Koppelingen**, open Intercom, kies **Details** en daarna **Ontkoppelen**. The Machine stopt met lezen. Wat hij al heeft binnengehaald, blijft staan.
- Op een gehoste Machine kun je ook op de installatiepagina naast Intercom op **Verwijderen** drukken.

## Verwijderen uit Intercom

Open in Intercom **Instellingen**, **Apps**, **Geïnstalleerde apps** en verwijder **The Machine**.
