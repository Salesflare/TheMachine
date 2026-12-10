---
title: Intercom
area: connections
summary: Klantgesprekken in je Intercom-workspace. Er wordt pas namens jou geantwoord als je het bericht verstuurt.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 9a2a6697452ff12d
---
## Wat wordt gelezen

Klantgesprekken in je Intercom-workspace: de laatste 7 dagen wanneer je koppelt, en daarna nieuwe gesprekken zodra ze binnenkomen. Ook wordt gelezen bij welke workspace en teamgenoot de login hoort. Bij een gesprek dat je team is gestart, wordt ook gelezen naar welke klant het is gestuurd, zodat de naam van die klant wordt weergegeven.

## Wat je ermee kunt doen

Met je eigen **Inloggen met Intercom** kan er namens jou op een gesprek worden geantwoord, maar pas nadat je voor precies die tekst op **Versturen** drukt. Er worden nooit gesprekken toegewezen of gesloten, tags toegevoegd of notities geschreven. Als je je eigen Intercom met je Fleet deelt, blijven je antwoorden beschikbaar. Een Intercom die via je Fleet met je is gedeeld, kan alleen lezen.

## To-do's uit Intercom

Bij een to-do uit Intercom staat de klant. Met **Bericht lezen** open je het gesprek. In het menu **⋮** staat **Openen in Intercom**. Bij elk bericht staat wie het heeft geschreven: de klant aan de ene kant, en je team en de bot aan de andere kant. Dat geldt ook wanneer een teamgenoot of campagne het gesprek is gestart. Het antwoord wordt in dat gesprek verstuurd, tenzij je om een e-mail vraagt.

Alleen gesprekken die aan jou zijn toegewezen of nog aan niemand zijn toegewezen, worden to-do's. Wanneer een teamgenoot een gesprek in Intercom oppakt, wordt de to-do vanzelf gesloten. Je kunt dit ongedaan maken met **Ongedaan maken**. Bij een Intercom die met je is gedeeld, zijn jouw gesprekken de gesprekken die zijn toegewezen aan de teamgenoot namens wie je schrijft.

Een Intercom-to-do wordt ook vanzelf gesloten zodra iemand in je team het gesprek in Intercom sluit, of antwoordt en de klant daarna niets meer heeft geschreven, als een antwoord het enige was waar de to-do om vroeg. Dit geldt ook als je antwoordde vlak voordat de to-do binnenkwam, voordat The Machine je antwoord had gelezen. Een notitie, een snooze of een antwoord van een bot telt nooit.

Als je Machine niet kan antwoorden in Intercom (omdat de Intercom alleen met je is gedeeld om te lezen, antwoorden niet zijn ingeschakeld of de koppeling ontbreekt), wordt het concept klaargezet voor verzending per e-mail. In de to-do staat waarom en wordt gevraagd **In plaats daarvan per e-mail versturen?**. Tik op **Koppel je eigen Intercom** in de to-do en log in om in Intercom te antwoorden. De to-do wordt dan opnieuw aangemaakt als antwoord in Intercom. Er wordt niets verstuurd voordat je het verstuurt.

Je eigen Intercom en een Intercom die met je is gedeeld voor dezelfde workspace lezen niet allebei: de gedeelde koppeling blijft inactief en de gesprekken worden naar je eigen koppeling verplaatst, elk maar één keer.

## Koppelen

1. In het dashboard: **Koppelingen**, **Klanten**, Intercom. Of op de installatiepagina van een gehoste Machine op app.themachine.computer/setup: **Meer bronnen**, Intercom. Koppel de Machine op je eigen computer eerst aan je account.
2. Druk op **Inloggen met Intercom**.
3. Geef The Machine (gemaakt door Salesflare) toestemming in Intercom. Je keert terug naar waar je begon.

Als je inlogt bij een andere workspace, wordt een tweede Intercom-account toegevoegd.

Heb je de koppeling vóór december 2026 gemaakt? Intercom laat The Machine mogelijk nog geen contactpersonen lezen. Gesprekken die door je team zijn gestart, tonen dan Onbekende afzender. Als dat gebeurt, staat dat in een to-do en wordt gevraagd om de koppeling één keer **Opnieuw koppelen**, ook als je de koppeling met je team deelt. Daarna wordt bij de gesprekken die al zijn binnengekomen ook de naam van de klant weergegeven, een paar tegelijk.

Staat dit er nog steeds nadat je opnieuw hebt gekoppeld? Dan kun je in die workspace geen apps goedkeuren. Vraag een Intercom-beheerder die apps kan installeren om in te loggen.

Intercom telt altijd als werk voor het bedrijf dat in de naam van de workspace staat.

## De koppeling verwijderen

- In het dashboard: **Koppelingen**, open Intercom en kies **Details**, daarna **Ontkoppelen**. Intercom wordt dan niet meer gelezen. Wat al is binnengekomen, blijft staan.
- Op een gehoste Machine kun je ook **Verwijderen** ernaast op je installatiepagina kiezen.

## De app verwijderen in Intercom

Open in Intercom Instellingen, Apps, Geïnstalleerde apps en verwijder The Machine.
