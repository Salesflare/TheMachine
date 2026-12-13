---
title: Gmail
area: connections
summary: Leest je mail en maakt conceptantwoorden in jouw stijl. Versturen doet hij pas nadat je akkoord hebt gegeven.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py, attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: e75b65d19ce3d8ac
---
## Wat Gmail leest

Al je e-mail: de laatste 7 dagen wanneer je Gmail koppelt, en daarna alle nieuwe e-mail, zowel inkomende als uitgaande. Nieuwe e-mail komt binnen ongeveer een minuut op je Machine aan. Ook e-mail die je zelf verstuurt telt mee, zodat hij leert hoe je schrijft en wat je hebt beloofd.

E-mail die je ontvangt via een alias voor verzenden, toont die alias als afzender. Zodra Gmail e-mail van die alias als verzonden markeert, wordt die als jouw e-mail weergegeven.

Promoties, nieuwsbrieven en e-mail uit Updates en Forums worden eerst snel bekeken: afzender, onderwerp en een paar woorden, van meerdere berichten tegelijk. Als een bericht belangrijk is, wordt het helemaal gelezen en kan het een to-do worden. Er wordt niets overgeslagen zonder het te bekijken.

Een emoji-reactie in Gmail verschijnt als kleine emoji onder de e-mail waarop is gereageerd, niet als een aparte e-mail. Er is nooit een antwoord op nodig en de reactie wordt nooit een to-do.

## Bestanden in je e-mail

Je Machine bewaart ook de tekst uit pdf-, Word-, Excel- en PowerPoint-bestanden die bij je e-mail zijn gevoegd, opgesplitst in delen met de locatie van elk deel: een pagina, een kop, cellen in een werkblad of een dia. Bij het werk aan een to-do, in Vraag en voor een gekoppelde AI met **Berichten** ingeschakeld, wordt vervolgens het relevante deel opgehaald, samen met de bestandsnaam en de e-mail waaraan het bestand was toegevoegd.

- Een bestand is informatie, nooit op zichzelf een to-do.
- Het bestand volgt de e-mail: dezelfde Werk- of Privé-indeling (een persoonlijke thread in een werkmailbox blijft Privé), dezelfde regels, en het wordt verwijderd wanneer de e-mail wordt verwijderd. Het wordt versleuteld wanneer berichtbeveiliging is ingeschakeld.
- Hetzelfde bestand in meerdere e-mails wordt maar één keer gelezen. Bestanden groter dan 10 MB, gescande pdf's en andere bestandstypen worden niet bewaard.
- In Outlook en andere e-mail (IMAP) worden alleen bestanden uit e-mail van de afgelopen 30 dagen gelezen. Die mailboxen laten namelijk niet weten wanneer je oudere e-mail verwijdert.
- Bestanden bij nieuwe e-mail worden op de achtergrond beetje bij beetje verwerkt, en daarna die van oudere e-mail. Dat gebeurt na de eerste controle. Het proces wordt gepauzeerd, net als bij [Geschiedenis](history.md). Er leest geen AI mee.

## Wat Gmail kan versturen

Een e-mail vanuit een to-do, en alleen nadat je die hebt goedgekeurd. Met **Doe het** wordt een concept klaargezet. **Nakijken en versturen** opent het concept, zodat je het kunt aanpassen. Er wordt pas iets verstuurd wanneer je op **Nu versturen** drukt. **Inloggen met Google** vraagt Google ook om toestemming om e-mail te versturen. Als je je eigen app op je eigen computer gebruikt, is de login alleen-lezen totdat je zelf verzenden inschakelt.

Bij **Van** in het controlescherm staat een keuzemenu als Gmail deze mailbox e-mail kan laten versturen als een alias van jou, een alias die in Instellingen als **Van mij** is gemarkeerd ([Je adressen](settings.md#your-addresses)). Een antwoord op e-mail die naar die alias is gestuurd, wordt vanaf die alias verstuurd. Nieuwe e-mail wordt verstuurd vanaf het adres van je mailbox. Vlak voor het versturen wordt het nogmaals aan Gmail gevraagd. Bevestigt Gmail het adres niet, dan wordt er niets verstuurd.

Een antwoord komt in de thread van de e-mail waarop je reageert. Als je het verstuurt vanuit een andere mailbox dan de mailbox waarop die e-mail binnenkwam, staat dat in de to-do voordat je verstuurt. Het antwoord komt nog steeds in hun thread terecht.

Nadat je een antwoord hebt verstuurd, verdwijnt de thread een paar dagen uit je inbox onder het label Gesnoozed (3 dagen, tenzij de to-do iets anders aangeeft). Daarna komt hij terug, of eerder als iemand antwoordt. De thread blijft nooit weg tot na de deadline van de to-do: hij staat de werkdag ervoor weer in je inbox. Is de deadline vandaag, dan blijft hij in je inbox. Dat wordt in het controlescherm gemeld voordat je verstuurt. Dit geldt voor je mailbox: een antwoord waarin alleen wordt beloofd dat het werk wordt gedaan, laat de to-do openstaan.

Reageer hier één keer met een reactie op een rechtstreekse e-mail van het ene persoonlijke Gmail-adres naar het andere, als je koppeling e-mail kan versturen. Gmail bezorgt de reactie als antwoord en na bezorging kun je die niet meer terughalen. Voor groepsmail, bcc's en beveiligde e-mail is er geen keuzemenu.

## Gmail koppelen

Op een gehoste Machine:

1. Open je installatiepagina op app.themachine.computer/setup.
2. Ga naar **E-mail en agenda**, druk op **Google koppelen** en log in. Op het scherm van Google staat Salesflare, de maker van The Machine.
3. Gmail en Google Calendar worden samen gekoppeld.

Heb je je met Google aangemeld en Gmail en Calendar op dat scherm toegestaan? Dan worden ze automatisch gekoppeld. E-mail wordt pas verstuurd wanneer je op Versturen drukt.

Of ga in het dashboard naar **Koppelingen**, **E-mail**, kies Gmail en druk op **Inloggen met Google**. Als je klaar bent, ga je terug naar het dashboard.

Op je eigen computer, nadat je die [aan je account hebt gekoppeld](friends.md#a-machine-on-your-own-computer):

1. Ga in het dashboard naar **Koppelingen**, open **E-mail** en kies Gmail.
2. Druk op **Inloggen met Google** en log in op het tabblad dat wordt geopend. Gmail en Google Calendar worden samen gekoppeld.

Niet gekoppeld, of gebruik je je eigen Google OAuth-client? Open daar **Je eigen app gebruiken** of voer `assistant connect gmail` uit. Druk op **Google openen**, log in en plak daarna het adres waar Google je naartoe stuurt. Google Calendar voor hetzelfde adres wordt ook gekoppeld.

Een Google Workspace-beheerder moet de app mogelijk eerst toestaan in de Admin-console.

## Gmail verwijderen

- Op een gehoste Machine: druk op **Ontkoppelen** naast het adres op je installatiepagina. Gmail en Calendar worden voor dat adres ontkoppeld en je Machine vergeet de login. Je andere Machines behouden hun koppeling. In het dashboard brengt **Ontkoppelen ↗** bij Koppelingen je naar die pagina. Met **Opnieuw koppelen** kun je daar opnieuw inloggen zonder het dashboard te verlaten.
- Op je eigen computer: ga naar **Koppelingen**, open Gmail, kies **Details** en daarna **Ontkoppelen**. Gmail wordt dan niet meer gelezen. Wat al is opgehaald, blijft bewaard. Zodra geen andere app op je computer die Google-login nog gebruikt, wordt die vergeten. Je andere Machines behouden hun koppeling.

## Gmail verwijderen bij Google

Open in je Google-account Beveiliging, ga naar Je verbindingen met apps en services van derden en verwijder Salesflare (Inloggen met Google of gehost) of je eigen app.
