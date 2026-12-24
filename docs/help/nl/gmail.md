---
title: Gmail
area: connections
summary: Leest je e-mail en stelt conceptantwoorden op in jouw stijl. Verstuur pas een e-mail nadat je die hebt goedgekeurd.
covers: connector:gmail
code: onboarding.py, machine/sources/google_api.py, next_actions.py, machine/search/attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: bb09c7c8220a3648
---
## Wat er wordt gelezen

Al je e-mail: de laatste 7 dagen wanneer je koppelt, en daarna alle nieuwe e-mail, inkomend en uitgaand. Nieuwe e-mail komt binnen ongeveer een minuut aan op je Machine. E-mail die je zelf verstuurt telt ook mee, zodat hij leert hoe je schrijft en wat je hebt beloofd.

E-mail die je ontvangt via een alias voor verzenden, toont die alias als afzender. Zodra Gmail e-mail van die alias als verzonden markeert, verschijnt die als jouw e-mail.

Promoties, nieuwsbrieven en e-mail uit Updates en Forums worden eerst kort bekeken: de afzender, het onderwerp en een paar woorden, vaak meerdere tegelijk. Als er iets belangrijks tussen zit, wordt dat volledig gelezen en kan het een to-do worden. Er wordt niets ongemerkt overgeslagen.

Een emoji-reactie in Gmail verschijnt als een kleine emoji onder de e-mail waarop is gereageerd, niet als een aparte e-mail. Er hoeft nooit op te worden gereageerd en het wordt nooit een to-do.

## Bestanden in je e-mail

Je Machine bewaart ook de tekst uit PDF-, Word-, Excel- en PowerPoint-bestanden die aan je e-mail zijn toegevoegd. De tekst wordt in stukken bewaard, met de locatie van elk stuk: een pagina, een kop, de cellen van een werkblad of een dia. Bij het werk aan een to-do, in Ask en voor een gekoppelde AI met **Berichten** ingeschakeld, wordt vervolgens het relevante stuk gebruikt, samen met de bestandsnaam en de e-mail waarbij het bestand zat.

- Een bestand is informatie, nooit op zichzelf een to-do.
- Het bestand volgt de e-mail: dezelfde categorie Werk of Persoonlijk (een persoonlijke thread in een werkmailbox blijft Persoonlijk), dezelfde regels, en het verdwijnt wanneer de e-mail verdwijnt. Het is versleuteld wanneer berichtenbescherming is ingeschakeld.
- Hetzelfde bestand in meerdere e-mails wordt maar één keer gelezen. Bestanden groter dan 10 MB, gescande PDF's en andere bestandstypen worden niet bewaard.
- Van Outlook en andere e-mail (IMAP) worden alleen bestanden gelezen uit e-mail van de afgelopen 30 dagen. Die mailboxen geven namelijk niet aan wanneer je oudere e-mail verwijdert.
- Bestanden bij nieuwe e-mail worden eerst stukje bij beetje op de achtergrond verwerkt, daarna die bij oudere e-mail. Dit gebeurt na de eerste controle. Net als bij [Geschiedenis](history.md) wordt het proces gepauzeerd. Er leest geen AI mee.

## Wat je ermee kunt versturen

Een e-mail vanuit een to-do, en pas nadat je die hebt goedgekeurd. **Doe het** maakt een concept; **Nakijken en versturen** opent het zodat je het kunt aanpassen. Er wordt pas iets verstuurd wanneer je op **Nu versturen** drukt. **Inloggen met Google** vraagt Google ook om toegang om e-mail te versturen. Gebruik je je eigen app op je eigen computer, dan is de login alleen-lezen totdat je zelf versturen instelt.

**Van** in het controleveld is een keuzemenu wanneer Gmail deze mailbox e-mail laat versturen als een van je aliassen (een alias die in Instellingen is gemarkeerd als **Van mij**, [Je adressen](settings.md#your-addresses)). Een antwoord op e-mail die via die alias is binnengekomen, wordt vanuit die alias verstuurd. Nieuwe e-mail wordt verstuurd vanuit het adres van je mailbox. Vlak voor het versturen wordt het opnieuw aan Gmail gevraagd. Als Gmail het adres niet bevestigt, wordt er niets verstuurd.

Een antwoord komt terecht in de thread van de e-mail waarop je reageert. Als het wordt verstuurd vanuit een andere mailbox dan de mailbox waarin die e-mail is binnengekomen, staat dat in de to-do voordat je verstuurt. Het antwoord komt nog steeds in hun thread terecht.

Nadat een antwoord is verstuurd, verdwijnt de thread een paar dagen uit je inbox onder het label Gesnoozed (3 dagen, tenzij de to-do iets anders aangeeft). Daarna komt hij terug, of eerder als iemand reageert. De thread blijft nooit weg tot na de deadline van de to-do: hij komt de werkdag ervoor terug. Is de deadline vandaag, dan blijft hij in je inbox. Je ziet dit in het controlescherm voordat je verstuurt. Zo werkt je mailbox: als een antwoord alleen belooft dat het werk wordt gedaan, blijft de to-do open.

Je kunt hier één emoji-reactie toevoegen aan een rechtstreekse e-mail van een persoonlijk Gmail-adres naar jouw adres, als je koppeling e-mail kan versturen. Gmail verstuurt die als antwoord. Na bezorging kan de reactie niet meer worden ingetrokken. Voor groepsmail, blinde kopieën en beveiligde e-mail is er geen keuzemenu.

## Koppelen

Op een gehoste Machine:

1. Open je installatiepagina op app.themachine.computer/setup.
2. Klik onder **E-mail en agenda** op **Google koppelen** en log in. Op het Google-scherm staat Salesflare, de maker van The Machine.
3. Gmail en Google Calendar worden samen gekoppeld.

Heb je je aangemeld met Google en op dat scherm toegang gegeven tot Gmail en Calendar? Dan worden ze automatisch gekoppeld. Er wordt alleen iets verstuurd nadat je het hebt goedgekeurd.

Of ga naar het dashboard: open **Koppelingen**, **E-mail**, kies Gmail en klik op **Inloggen met Google**. Daarna kom je terug in het dashboard.

Op je eigen computer, nadat die [aan je account is gekoppeld](friends.md#a-machine-on-your-own-computer):

1. Open in het dashboard **Koppelingen**, dan **E-mail**, en kies Gmail.
2. Klik op **Inloggen met Google** en log in in het tabblad dat wordt geopend. Gmail en Google Calendar worden samen gekoppeld.

Door de koppeling wordt je Machine aan je account gekoppeld. Voor Gmail moet je nog steeds apart inloggen met Google. Staat er bij een Gmail-koppeling **Nog niet ingesteld**, klik dan op **Gmail koppelen** om toegang te geven. Tot die tijd wacht de koppeling en telt dit niet als een mislukte synchronisatie.

Is je Machine niet gekoppeld, of gebruik je je eigen Google OAuth-client? Open daar **Je eigen app gebruiken** of voer `assistant connect gmail` uit. Klik op **Google openen**, log in en plak daarna het adres waar Google je naartoe stuurt. Google Calendar voor hetzelfde adres wordt ook gekoppeld.

Een Google Workspace-beheerder moet de app mogelijk eerst toestaan in de Admin-console.

## Ontkoppelen

- Op een gehoste Machine: klik naast het adres op je installatiepagina op **Ontkoppelen**. Gmail en Calendar voor dat adres worden dan ontkoppeld en je Machine vergeet de login. Je andere Machines behouden hun eigen koppelingen. Via **Ontkoppelen ↗** bij Koppelingen in het dashboard kom je op die pagina. Met **Opnieuw koppelen** log je daar opnieuw in zonder het dashboard te verlaten.
- Op je eigen computer: open **Koppelingen**, open Gmail, kies **Details** en daarna **Ontkoppelen**. Je Machine stopt met lezen. Alles wat al is binnengehaald, blijft bewaard. Als niets anders die Google-login gebruikt, wordt die vergeten. Je andere Machines behouden hun eigen koppelingen.

## Verwijderen bij Google

Open in je Google-account Beveiliging en daarna Je koppelingen met apps en services van derden. Verwijder daar Salesflare (Inloggen met Google of gehoste versie) of je eigen app.
