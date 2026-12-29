---
title: Gmail
area: connections
summary: Leest je e-mail en maakt conceptantwoorden in jouw stijl. Verstuur een e-mail pas nadat je die hebt goedgekeurd.
covers: connector:gmail
code: onboarding.py, machine/sources/google_api.py, next_actions.py, machine/search/attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: c7d1546a0af4a304
---
## Wat er wordt gelezen

Al je e-mail: de laatste 7 dagen wanneer je koppelt, daarna alle nieuwe e-mail, inkomend en uitgaand. Nieuwe e-mail staat binnen ongeveer een minuut op je Machine. Ook e-mail die je verstuurt telt mee, zodat hij leert hoe je schrijft en wat je hebt beloofd.

E-mail die je ontvangt via een alias waarmee je kunt verzenden, toont die alias als afzender. Wanneer Gmail e-mail van die alias markeert als verzonden, wordt die als jouw e-mail weergegeven.

Promoties, nieuwsbrieven en e-mail uit Updates en Forums worden eerst vluchtig bekeken: de afzender, het onderwerp en een paar woorden, vaak meerdere tegelijk. Als iets belangrijk is, wordt het volledig gelezen en kan het een to-do worden. Er wordt niets overgeslagen zonder het te bekijken.

Een emoji-reactie in Gmail wordt weergegeven als een kleine emoji onder de e-mail waarop die reageert, niet als een aparte e-mail. Er hoeft nooit op gereageerd te worden en het wordt nooit een to-do.

## Bestanden in je e-mail

Je Machine bewaart ook de tekst uit PDF-, Word-, Excel- en PowerPoint-bestanden die aan je e-mail zijn toegevoegd. Die wordt opgesplitst in delen, met erbij waar elk deel staat: een pagina, een kop, cellen in een werkblad of een dia. Het werk voor een to-do, Vraag en een gekoppelde AI met **Berichten** ingeschakeld krijgen vervolgens het deel met het antwoord, samen met de bestandsnaam en de e-mail waaraan het bestand was toegevoegd.

- Een bestand is informatie, nooit op zichzelf een to-do.
- Het volgt de e-mail: dezelfde Werk- of Privéclassificatie (een privégesprek in een zakelijke mailbox blijft Privé), dezelfde regels en het wordt verwijderd wanneer de e-mail wordt verwijderd. Versleuteld wanneer berichtbeveiliging is ingeschakeld.
- Hetzelfde bestand in meerdere e-mails wordt maar één keer gelezen. Bestanden groter dan 10 MB, gescande PDF's en andere bestandstypen worden niet bewaard.
- Vanuit Outlook en andere e-mail (IMAP) worden alleen bestanden in e-mail van de afgelopen 30 dagen gelezen: die mailboxen geven niet door wanneer je oudere e-mail verwijdert.
- Bestanden uit nieuwe e-mail komen na de eerste controle op de achtergrond beetje bij beetje binnen, daarna die uit oudere e-mail. Het proces wordt gepauzeerd, net als bij [Geschiedenis](history.md). Geen AI leest ze.

## Wat ermee kan worden verstuurd

Een e-mail vanuit een to-do, en pas nadat je die hebt goedgekeurd. **Doe het** maakt een concept. **Nakijken en versturen** opent het zodat je het kunt aanpassen. Er wordt pas iets verstuurd wanneer je op **Nu versturen** drukt. **Inloggen met Google** vraagt Google ook om toestemming om te versturen. Met je eigen app op je eigen computer is de login alleen-lezen, totdat je zelf verzending toevoegt.

Bij **Van** in de controle staat een keuzemenu als Gmail met deze mailbox kan verzenden als een alias van jou (een alias die in Instellingen als **Van mij** is gemarkeerd, [Je adressen](settings.md#your-addresses)). Een antwoord op e-mail die via die alias is binnengekomen, wordt vanaf die alias verstuurd. Nieuwe e-mail wordt verstuurd vanaf het adres van je mailbox. Vlak voor het versturen wordt het opnieuw aan Gmail gevraagd. Als Gmail het adres niet bevestigt, wordt er niets verstuurd.

Een antwoord komt terecht in de thread van de e-mail waarop je reageert. Als het wordt verstuurd vanuit een andere mailbox dan die waarin de e-mail is binnengekomen, staat dat in de to-do voordat je verstuurt. Het antwoord komt nog steeds in hun thread terecht.

Nadat een antwoord is verstuurd, verdwijnt de thread een paar dagen uit je inbox onder het label Gesnoozed (3 dagen, tenzij de to-do iets anders aangeeft). Daarna komt die terug, of eerder als iemand antwoordt. De thread blijft nooit weg tot na de deadline van de to-do: hij komt de werkdag ervoor terug. Als de deadline vandaag is, blijft hij in je inbox. Dat staat in de controle voordat je verstuurt. Het is jouw mailbox: een antwoord dat alleen belooft het werk te doen, laat de to-do openstaan.

Reageer hier één keer op een directe e-mail van het ene persoonlijke Gmail-adres naar het andere, als je verbinding e-mail kan versturen. Gmail verstuurt de reactie als antwoord en je kunt die na bezorging niet meer intrekken. Voor groepsmail, blinde kopieën en beveiligde e-mail is er geen keuzemenu.

## Gmail koppelen

Op een gehoste Machine:

1. Open je installatiepagina op app.themachine.computer/setup.
2. Druk onder **E-mail en agenda** op **Google koppelen** en log in. Op het scherm van Google staat Salesflare, de maker van The Machine.
3. Gmail en Google Calendar worden tegelijk gekoppeld.

Ben je ingelogd met Google en heb je op dat scherm toegang tot Gmail en Calendar gegeven? Dan worden ze automatisch gekoppeld. Er wordt alleen met jouw toestemming verstuurd.

Of ga in het dashboard naar **Koppelingen**, **E-mail**, kies Gmail en druk op **Inloggen met Google**. Als je klaar bent, kom je terug in het dashboard.

Op je eigen computer, nadat die [aan je account is gekoppeld](friends.md#a-machine-on-your-own-computer):

1. Open in het dashboard **Koppelingen**, ga naar **E-mail** en kies Gmail.
2. Druk op **Inloggen met Google** en log in op het tabblad dat wordt geopend. Gmail en Google Calendar worden tegelijk gekoppeld.

Door je Machine te koppelen, wordt die aan je account verbonden. Voor Gmail is nog steeds een aparte Google-login nodig. Staat er bij een Gmail-koppeling **Nog niet ingesteld**, druk dan op **Gmail koppelen** om toegang te geven. Tot die tijd wacht de koppeling en telt die niet als een mislukte synchronisatie.

Liever niet koppelen? Gebruik je eigen Google OAuth-client: open daar **Je eigen app gebruiken** of voer `assistant connect gmail` uit. Druk op **Google openen** en log in. Google Calendar voor hetzelfde adres wordt ook gekoppeld.

In de app van The Machine op je telefoon of computer, en in een browser op de computer waarop je Machine draait, gaat de installatie vanzelf verder zodra je toegang hebt gegeven.

Druk in een andere browser op **Openen in de app van The Machine**. De installatie gaat daar verder en de pagina die je hebt achtergelaten wordt vanzelf bijgewerkt. Staat de app niet op dit apparaat? Druk op **Download de app** of **In plaats daarvan een adres plakken**. Geef toegang en kopieer daarna het adres van de pagina die niet opent. Plak dat in het dashboard.

Heb je de Google-pagina gesloten of ben je pas later teruggekomen? De installatie staat nog open: druk op **Google opnieuw openen**.

Een Google Workspace-beheerder moet de app mogelijk eerst toestaan in de Admin-console.

## Gmail verwijderen

- Op een gehoste Machine: druk op **Ontkoppelen** naast het adres op je installatiepagina. Gmail en Calendar worden voor dat adres verwijderd en je Machine vergeet de login. Je andere Machines behouden hun koppeling. Via **Ontkoppelen ↗** bij Koppelingen in het dashboard ga je naar die pagina. Met **Opnieuw koppelen** log je daar opnieuw in zonder het dashboard te verlaten.
- Op je eigen computer: ga naar **Koppelingen**, open Gmail, kies **Details** en daarna **Ontkoppelen**. Gmail wordt niet meer gelezen. Wat al is binnengehaald, blijft bewaard. Als geen andere dienst die Google-login nog gebruikt, wordt die vergeten. Je andere Machines behouden hun koppeling.

## De app verwijderen bij Google

Open in je Google-account Beveiliging, ga naar Je verbindingen met apps en services van derden en verwijder Salesflare (Inloggen met Google of gehost) of je eigen app.
