---
title: Intercom
area: connections
summary: Klantgesprekken in je Intercom-werkruimte. Er wordt pas geantwoord nadat je het verstuurt, namens jou.
covers: connector:intercom
code: connectors/intercom.py, machine/sending/intercom_send.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 38d3034b60dcf990
---
## Wat er wordt gelezen

Klantgesprekken in je Intercom-werkruimte: de afgelopen 7 dagen wanneer je koppelt, en daarna nieuwe gesprekken zodra ze binnenkomen. Ook wordt gelezen bij welke werkruimte en teamgenoot de login hoort. Als je team een gesprek heeft gestart, wordt ook gelezen naar welke klant het is gestuurd, zodat diens naam wordt getoond.

De inbox en berichtweergave laten witruimte tussen alinea's in elke chatballon, ook bij een alleen-lezen koppeling die met je is gedeeld. Enkele regeleinden blijven enkel. Oudere gesprekken krijgen hun witruimte terug wanneer ze bij een gewone synchronisatie binnenkomen.

## Wat ermee kan

Met je eigen **Inloggen met Intercom** kan er namens jou op een gesprek worden gereageerd, maar alleen nadat je op **Versturen** drukt bij die exacte tekst. Er worden nooit gesprekken toegewezen of gesloten, tags toegevoegd of notities geschreven. Als je je eigen Intercom deelt met je Fleet, blijven je antwoorden behouden. Een Intercom die via je Fleet met je is gedeeld, kan alleen lezen.

Bestanden bij het concept worden samen met het antwoord in hetzelfde gesprek meegestuurd: maximaal 10 bestanden, met een totale grootte van 18 MB. Open ze vanuit de to-do voordat je iets verstuurt. Als Intercom een bestand weigert, staat dat in de to-do en wordt er niets verstuurd.

Deze koppeling ondersteunt geen reacties op berichten.

## To-do's uit Intercom

Een to-do uit Intercom toont de klant. Met **Bericht lezen** open je het gesprek; in het menu **⋮** staat **Openen in Intercom**. Elk bericht staat onder de naam van de schrijver: de klant aan de ene kant, en je team en de bot aan de andere kant. Dat geldt ook wanneer een teamgenoot of campagne het gesprek heeft gestart. Het antwoord wordt in dat gesprek verstuurd, samen met de bijbehorende bestanden, tenzij je duidelijk om een ander kanaal vraagt.

Een gesprek in een gedeelde supportinbox blijft bij het team, tenzij het aan jou is toegewezen, om jou vraagt of een teamgenoot het aan je overdraagt. Wanneer een teamgenoot een gesprek oppakt in Intercom, wordt de bijbehorende to-do automatisch gesloten, met **Ongedaan maken**. Bij een Intercom die met je is gedeeld, zijn de gesprekken van jou de gesprekken die zijn toegewezen aan de teamgenoot namens wie je schrijft.

Een to-do uit Intercom wordt ook automatisch gesloten zodra iemand uit het team het gesprek in Intercom sluit, of erop antwoordt en de klant daarna niets meer heeft geschreven, als de to-do alleen om een antwoord vroeg. Dat geldt ook wanneer je net voor de to-do antwoordde, voordat The Machine je antwoord had gelezen. Een notitie, snooze of antwoord van een bot telt nooit mee.

Als je Machine niet kan antwoorden in Intercom, omdat de koppeling alleen-lezen met je is gedeeld, antwoorden niet zijn ingeschakeld of Intercom niet is gekoppeld, wordt het concept in plaats daarvan per e-mail verstuurd. In de to-do staat waarom en wordt gevraagd: **In plaats daarvan per e-mail versturen?** Tik op **Koppel je eigen Intercom** in de to-do en log in om in Intercom te antwoorden. De to-do wordt dan opnieuw aangemaakt als antwoord in Intercom. Er wordt niets verstuurd voordat je het verstuurt.

Je eigen Intercom en een Intercom die met je is gedeeld voor dezelfde werkruimte lezen niet allebei mee: de gedeelde koppeling blijft inactief en de gesprekken worden naar je eigen koppeling verplaatst, één keer per gesprek.

## Koppelen

1. Ga in het dashboard naar **Koppelingen**, **Klanten** en Intercom. Of ga op de installatiepagina van een gehoste Machine op app.themachine.computer/setup naar **Meer bronnen** en kies Intercom. Koppel je eigen computer eerst aan je account.
2. Druk op **Inloggen met Intercom**.
3. Geef The Machine (gemaakt door Salesflare) toestemming in Intercom. Je keert terug naar waar je begon.

Als je inlogt op een andere werkruimte, wordt er een tweede Intercom-account toegevoegd.

Heb je al vóór december 2026 gekoppeld? Intercom staat The Machine misschien nog niet toe om contacten te lezen. Een gesprek dat je team is gestart, toont dan Onbekende afzender. In dat geval vraagt een to-do je om het een keer **Opnieuw koppelen**. Daarna krijgen ook gesprekken die al zijn binnengehaald de naam van de klant, enkele tegelijk.

Staat de onbekende afzender er nog steeds na het opnieuw koppelen? Dan kun je geen apps goedkeuren in die werkruimte. Vraag een Intercom-beheerder die apps kan installeren om in te loggen.

Intercom telt altijd als werk voor het bedrijf dat bij de naam van de werkruimte hoort.

## Delen met je Werk-Fleet

Open je Werk-Fleet in **Fleet**, ga naar **Gedeelde koppelingen** en kies **Intercom delen**. Controleer de namen en e-mailadressen om te kiezen wie toegang krijgt. Druk op **Inloggen om te delen**, log in op dezelfde werkruimte en geef toestemming aan **The Machine (alleen-lezen)**. Teamgenoten krijgen een aparte login waarmee ze alleen kunnen lezen. Je eigen koppeling kan nog steeds antwoorden. Als inloggen met alleen-lezen nog niet beschikbaar is, wordt het delen uitgesteld.

Deel je je eigen login al? Open Intercom in **Koppelingen** en kies **Overschakelen op alleen-lezen**. Teamgenoten kunnen blijven lezen terwijl je inlogt. Hun Machines vervangen de oude kopie bij de volgende synchronisatie. Wil je een oude kopie buiten The Machine intrekken, verwijder dan **The Machine** in Intercom en koppel je eigen koppeling opnieuw om antwoorden weer in te schakelen.

Wanneer iemand vertrekt of je het delen stopzet, verwijdert diens Machine de gedeelde kopie. Ga in Intercom naar **Instellingen**, **Apps**, **Geïnstalleerde apps** en verwijder **The Machine (alleen-lezen)** om een login voor alleen-lezen in te trekken. Je eigen antwoorden blijven werken. Als je nog steeds deelt, log je opnieuw in zodat teamgenoten kunnen blijven lezen.

Heb je een token gedeeld dat je in de CLI hebt geplakt? Vervang het dan door een token van een speciale app voor alleen-lezen wanneer iemand vertrekt. Trek het oude token in Intercom in.

## Verwijderen

- Ga in het dashboard naar **Koppelingen**, open Intercom en kies **Details** en vervolgens **Ontkoppelen**. Intercom wordt dan niet meer gelezen. Wat al is binnengehaald, blijft staan.
- Op een gehoste Machine kun je ook op **Verwijderen** ernaast op je installatiepagina drukken.

## Verwijderen uit Intercom

Open in Intercom Settings, Apps, Installed apps en verwijder The Machine.
