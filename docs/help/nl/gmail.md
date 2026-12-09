---
title: Gmail
area: connections
summary: Leest je e-mail en maakt conceptantwoorden in jouw stijl. Er wordt pas een e-mail verstuurd nadat je die hebt goedgekeurd.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: 49def3a68bd6bd92
---
## Wat er wordt gelezen

Alle e-mail: die van de afgelopen 7 dagen op het moment dat je koppelt, en daarna alle nieuwe inkomende en uitgaande e-mail. Nieuwe e-mail staat binnen ongeveer een minuut op je Machine. Ook e-mail die je verstuurt telt mee, zodat hij leert hoe je schrijft en wat je hebt beloofd.

E-mail met promoties, nieuwsbrieven, updates en forums wordt eerst vluchtig bekeken: de afzender, het onderwerp en een paar woorden, vaak van meerdere berichten tegelijk. Als een bericht belangrijk is, wordt het helemaal gelezen en kan het een to-do worden. Geen bericht wordt ongezien overgeslagen.

Een emoji-reactie in Gmail verschijnt als kleine emoji onder de e-mail waarop wordt gereageerd, niet als een aparte e-mail. Er hoeft nooit op te worden gereageerd en de reactie wordt nooit een to-do.

## Wat er kan worden verstuurd

Een e-mail vanuit een to-do, en alleen nadat je die hebt goedgekeurd. **Doe het** maakt een concept. **Nakijken en versturen** opent het concept zodat je het kunt bewerken. Er wordt pas iets verstuurd als je op **Nu versturen** drukt. **Inloggen met Google** vraagt Google ook om toestemming om e-mails te versturen. Als je je eigen app op je eigen computer gebruikt, is de login alleen-lezen totdat je zelf de mogelijkheid om e-mails te versturen toevoegt.

Bij **Van** in het controlevenster zie je een keuzelijst als Gmail dit postvak e-mails kan laten versturen als een van je aliassen (een alias die in Instellingen als **Van mij** is gemarkeerd, [Je adressen](settings.md#your-addresses)). Een antwoord op e-mail die naar die alias is gestuurd, wordt vanaf die alias verstuurd. Nieuwe e-mail wordt verstuurd vanaf het adres van je postvak. Vlak voor het versturen vraagt Gmail opnieuw om bevestiging. Als Gmail het adres niet bevestigt, wordt er niets verstuurd.

Een antwoord komt in de e-mailthread waarop je reageert. Als het wordt verstuurd vanuit een ander postvak dan het postvak waar de oorspronkelijke e-mail op binnenkwam, staat dat in de to-do voordat je het verstuurt. Het antwoord komt nog steeds in dezelfde thread terecht.

Nadat een antwoord is verstuurd, verdwijnt de thread een paar dagen uit je inbox onder het label Gesnoozed (3 dagen, tenzij de to-do iets anders aangeeft). Daarna komt de thread terug, of eerder als iemand antwoordt. De thread blijft nooit weg tot na de deadline van de to-do: hij komt de werkdag ervoor terug. Is de deadline vandaag, dan blijft de thread in je inbox. Dat staat in het controlevenster voordat je het antwoord verstuurt. Dat geldt voor je postvak: een antwoord waarin je alleen belooft het werk te doen, houdt de to-do open.

## Koppelen

Op een gehoste Machine:

1. Open je installatiepagina op app.themachine.computer/setup.
2. Druk onder **E-mail en agenda** op **Google koppelen** en log in. Op het scherm van Google staat Salesflare, de maker van The Machine.
3. Gmail en Google Agenda worden samen gekoppeld.

Heb je je geregistreerd met Google en op dat scherm toegang gegeven tot Gmail en Agenda? Dan worden ze automatisch gekoppeld. Er wordt pas iets verstuurd als je op **Versturen** drukt.

Of ga naar het dashboard: **Koppelingen**, **E-mail**, kies Gmail en druk op **Inloggen met Google**. Daarna ga je terug naar het dashboard.

Op je eigen computer, zodra die [aan je account is gekoppeld](friends.md#a-machine-on-your-own-computer):

1. Open in het dashboard **Koppelingen**, daarna **E-mail**, en kies Gmail.
2. Druk op **Inloggen met Google** en log in op het tabblad dat wordt geopend. Gmail en Google Agenda worden samen gekoppeld.

Niet gekoppeld, of gebruik je je eigen Google OAuth-client? Open daar **Je eigen app gebruiken** of voer `assistant connect gmail` uit. Druk op **Google openen**, log in en plak daarna het adres waar Google je naartoe stuurt. Google Agenda voor hetzelfde adres wordt ook gekoppeld.

Een Google Workspace-beheerder moet de app mogelijk eerst toestaan in de Beheerdersconsole.

## Verwijderen

- Op een gehoste Machine: druk naast het adres op je installatiepagina op **Ontkoppelen**. Gmail en Agenda worden voor dat adres verwijderd en je Machine vergeet de login. Je andere Machines behouden hun eigen login. In het dashboard brengt **Ontkoppelen ↗** bij Koppelingen je daarheen. Met **Opnieuw koppelen** log je daar opnieuw in zonder het dashboard te verlaten.
- Op je eigen computer: open **Koppelingen**, open Gmail, kies **Details** en druk daarna op **Ontkoppelen**. E-mail wordt niet meer gelezen. Wat al is binnengehaald, blijft staan. Als geen andere dienst op die Machine die Google-login gebruikt, vergeet de Machine de login. Je andere Machines behouden hun eigen login.

## Verwijderen uit Google

Open in je Google-account Beveiliging en daarna Je verbindingen met apps en services van derden. Verwijder Salesflare (Inloggen met Google of gehoste Machine) of je eigen app.
