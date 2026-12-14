---
title: Gmail
area: connections
summary: Leest je e-mail en maakt conceptantwoorden in jouw stijl. Verstuurde e-mails pas nadat je ze hebt goedgekeurd.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py, attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: 90401dd20d64c705
---
## Wat het leest

Al je e-mail: de laatste 7 dagen wanneer je koppelt, en daarna alle nieuwe berichten, inkomend en uitgaand. Nieuwe e-mail komt binnen ongeveer een minuut op je Machine. Ook e-mail die je verstuurt telt mee, zodat hij leert hoe je schrijft en wat je hebt beloofd.

E-mail die je ontvangt via een alias voor verzenden als, toont die alias als afzender. Wanneer Gmail e-mail van die alias als verzonden markeert, wordt die als van jou weergegeven.

Promoties, nieuwsbrieven en e-mail uit Updates en Forums worden eerst kort bekeken: de afzender, het onderwerp en een paar woorden, veel berichten tegelijk. Als een bericht belangrijk is, wordt het helemaal gelezen en kan het een to-do worden. Er wordt niets ongezien overgeslagen.

Een emoji-reactie vanuit Gmail wordt als kleine emoji onder de e-mail weergegeven waarop die reageert, niet als een aparte e-mail. Er hoeft nooit op te worden gereageerd en het wordt nooit een to-do.

## Bestanden in je e-mail

Je Machine bewaart ook de tekst uit PDF-, Word-, Excel- en PowerPoint-bestanden die bij je e-mail zijn gevoegd. Dat gebeurt in delen, met de locatie van elk deel: een pagina, een kop, cellen in een werkblad of een dia. Het werk van een to-do, Vraag en een gekoppelde AI met **Berichten** ingeschakeld krijgen vervolgens het deel dat antwoord geeft, samen met de naam van het bestand en de e-mail waarbij het zat.

- Een bestand is informatie, nooit op zichzelf een to-do.
- Het volgt de e-mail: hetzelfde Werk of Privé (een persoonlijke thread in een werkmailbox blijft Privé), dezelfde regels, en het verdwijnt als de e-mail verdwijnt. Versleuteld wanneer berichtbeveiliging is ingeschakeld.
- Hetzelfde bestand in meerdere e-mails wordt één keer gelezen. Bestanden groter dan 10 MB, gescande pdf's en andere bestandstypen worden niet bewaard.
- Van Outlook en andere e-mail (IMAP) worden alleen bestanden uit e-mail van de laatste 30 dagen gelezen. Die mailboxen geven niet door wanneer je oudere e-mail verwijdert.
- Bestanden uit nieuwe e-mail worden op de achtergrond in kleine aantallen verwerkt, daarna die uit oudere e-mail, na de eerste controle. Dit wordt gepauzeerd zoals bij [Geschiedenis](history.md). Geen AI leest ze.

## Wat het kan versturen

Een e-mail vanuit een to-do, en alleen nadat je die hebt goedgekeurd. **Doe het** maakt een concept; **Nakijken en versturen** opent het zodat je het kunt bewerken, en er wordt niets verstuurd tot je op **Nu versturen** drukt. **Inloggen met Google** vraagt Google ook om toestemming om te versturen. Met je eigen app op je eigen computer is de login alleen-lezen, totdat je zelf versturen toevoegt.

**Van** in de controle is een kleine keuzelijst wanneer Gmail deze mailbox e-mail laat versturen als een alias van jou (een alias met het label **Van mij** in Instellingen, [Je adressen](settings.md#your-addresses)). Een antwoord op e-mail die via die alias binnenkwam, wordt vanaf die alias verstuurd. Nieuwe e-mail wordt verstuurd vanaf het adres van je mailbox. Vlak voor het versturen wordt het opnieuw aan Gmail gevraagd: als Gmail het adres niet bevestigt, wordt er niets verstuurd.

Een antwoord komt in de thread van de e-mail waarop je reageert. Als het wordt verstuurd vanuit een andere mailbox van jou dan die waarin de e-mail binnenkwam, staat dat in de to-do voordat je verstuurt. Het antwoord komt nog steeds in hun thread terecht.

Nadat een antwoord is verstuurd, verdwijnt de thread een paar dagen uit je inbox onder het label Snoozed (3 dagen, tenzij de to-do iets anders aangeeft). Daarna komt die terug, of eerder als iemand antwoordt. De thread blijft nooit weg tot na de deadline van de to-do: hij komt de werkdag ervoor terug. Is de deadline vandaag, dan blijft hij in je inbox. Dat staat in de controle voordat je verstuurt. Dit geldt voor jouw mailbox: een antwoord dat alleen belooft het werk te doen, laat de to-do openstaan.

Reageer eenmalig vanuit hier op een rechtstreekse e-mail van een persoonlijk Gmail-adres naar dat van jou, als je koppeling kan versturen. Gmail bezorgt dit als antwoord en je kunt het na bezorging niet terughalen. Voor groepsmail, blinde kopieën en beveiligde e-mail is er geen keuzelijst.

## Gmail koppelen

Op een gehoste Machine:

1. Open je installatiepagina op app.themachine.computer/setup.
2. Druk onder **Mail en agenda** op **Google koppelen** en log in. Op het scherm van Google staat Salesflare, het bedrijf achter The Machine.
3. Gmail en Google Calendar worden samen gekoppeld.

Heb je je aangemeld met Google en op dat scherm Gmail en Calendar toegestaan? Dan worden ze automatisch gekoppeld. Er wordt pas iets verstuurd als je op Versturen drukt.

Of open in het dashboard **Koppelingen**, **E-mail**, kies Gmail en druk op **Inloggen met Google**. Daarna keer je terug naar het dashboard.

Op je eigen computer, zodra die [aan je account is gekoppeld](friends.md#a-machine-on-your-own-computer):

1. Open in het dashboard **Koppelingen**, daarna **E-mail**, en kies Gmail.
2. Druk op **Inloggen met Google** en log in in het tabblad dat wordt geopend. Gmail en Google Calendar worden samen gekoppeld.

Door de koppeling wordt de Machine aan je account gekoppeld. Voor Gmail moet je nog apart inloggen bij Google. Staat er bij een Gmail-koppeling **Nog niet ingesteld**, druk dan op **Gmail koppelen** om toegang te geven. Tot die tijd wacht de koppeling en telt die niet als een mislukte synchronisatie.

Niet gekoppeld, of gebruik je je eigen Google OAuth-client? Open daar **Je eigen app gebruiken**, of voer `assistant connect gmail` uit. Druk op **Google openen**, log in en plak daarna het adres waar Google je naartoe stuurt. Google Calendar voor hetzelfde adres wordt ook gekoppeld.

Een Google Workspace-beheerder moet de app mogelijk eerst toestaan in de beheerdersconsole.

## Gmail verwijderen

- Op een gehoste Machine: druk op **Ontkoppelen** naast het adres op je installatiepagina. Gmail en Calendar worden dan voor dat adres verwijderd en je Machine vergeet de login. Je andere Machines behouden hun login. In het dashboard brengt **Ontkoppelen ↗** bij Koppelingen je daarheen. Met **Opnieuw koppelen** log je daar opnieuw in zonder het dashboard te verlaten.
- Op je eigen computer: open **Koppelingen**, open Gmail, kies **Details** en daarna **Ontkoppelen**. Gmail wordt dan niet meer gelezen. Wat al is binnengehaald, blijft staan. Als niets anders die Google-login gebruikt, wordt die vergeten. Je andere Machines behouden hun login.

## De app verwijderen bij Google

Open in je Google-account Beveiliging, daarna Je koppelingen met apps en services van derden, en verwijder Salesflare (Inloggen met Google of gehost) of je eigen app.
