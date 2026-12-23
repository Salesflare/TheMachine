---
title: Gmail
area: connections
summary: Leest je e-mail en maakt conceptantwoorden in jouw stijl. Verstuur pas een e-mail nadat je die hebt goedgekeurd.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py, machine/search/attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: 4c90de9b9bc34fd8
---
## Wat er wordt gelezen

Al je e-mail: de laatste 7 dagen wanneer je koppelt, en daarna alle nieuwe e-mail, inkomend en uitgaand. Nieuwe e-mail staat binnen ongeveer een minuut op je Machine. Ook e-mail die je verstuurt telt mee, zodat hij leert hoe je schrijft en wat je hebt beloofd.

E-mail die je ontvangt via een alias voor verzenden als, toont die alias als afzender. Wanneer Gmail e-mail van die alias als verzonden markeert, wordt die als jouw e-mail weergegeven.

Promoties, nieuwsbrieven en e-mail uit Updates en Forums worden eerst kort bekeken: de afzender, het onderwerp en een paar woorden, vaak meerdere tegelijk. Als iets belangrijk is, wordt het helemaal gelezen en kan het een to-do worden. Er wordt niets overgeslagen zonder dat het is bekeken.

Een emoji-reactie in Gmail wordt weergegeven als een kleine emoji onder de e-mail waarop is gereageerd, niet als een aparte e-mail. Een reactie hoeft nooit beantwoord te worden en wordt nooit een to-do.

## Bestanden in je e-mail

Je Machine bewaart ook de tekst van PDF-, Word-, Excel- en PowerPoint-bestanden die bij je e-mail zijn gevoegd, opgedeeld in stukken, met de locatie van elk stuk: een pagina, een kop, cellen in een werkblad of een dia. Het werk van een to-do, **Vraag het** en een gekoppelde AI met **Berichten** ingeschakeld krijgen vervolgens het relevante stuk, met de bestandsnaam en de e-mail waarbij het zat.

- Een bestand is informatie, nooit op zichzelf een to-do.
- Het bestand volgt de e-mail: dezelfde categorie Werk of Persoonlijk (een persoonlijke thread in een werkmailbox blijft Persoonlijk), dezelfde regels, en het verdwijnt wanneer de e-mail verdwijnt. Het is versleuteld als berichtbeveiliging is ingeschakeld.
- Hetzelfde bestand in meerdere e-mails wordt maar één keer gelezen. Bestanden groter dan 10 MB, gescande PDF's en andere bestandstypen worden niet bewaard.
- Van Outlook en andere e-mail (IMAP) worden alleen bestanden gelezen uit e-mail van de laatste 30 dagen. Die mailboxen geven niet door wanneer je oudere e-mail verwijdert.
- Bestanden uit nieuwe e-mail worden op de achtergrond stukje bij beetje verwerkt, daarna die uit oudere e-mail, na de eerste controle. Dit wordt gepauzeerd zoals bij [Geschiedenis](history.md). Er leest geen AI mee.

## Wat ermee kan worden verstuurd

Een e-mail vanuit een to-do, en alleen nadat je die hebt goedgekeurd. **Doe het** maakt een concept. **Nakijken en versturen** opent het concept zodat je het kunt bewerken. Er wordt niets verstuurd tot je op **Nu versturen** drukt. **Inloggen met Google** vraagt Google ook om toestemming om e-mail te versturen. Met je eigen app op je eigen computer is de login alleen-lezen totdat je zelf versturen instelt.

Bij **Van** in het controlescherm staat een keuzelijst als Gmail deze mailbox e-mail kan laten versturen als een alias van jou (een alias die in Instellingen als **Van mij** is gemarkeerd, [Je adressen](settings.md#your-addresses)). Een antwoord op e-mail die via die alias is binnengekomen, wordt vanaf die alias verstuurd. Nieuwe e-mail wordt verstuurd vanaf het adres van je mailbox. Vlak voor het versturen vraagt Gmail het opnieuw: als Gmail het adres niet bevestigt, wordt er niets verstuurd.

Een antwoord komt in de thread van de e-mail waarop je reageert. Als het wordt verstuurd vanuit een andere mailbox dan de mailbox waarin die e-mail binnenkwam, geeft de to-do dat aan voordat je verstuurt. Het antwoord komt nog steeds in hun thread terecht.

Nadat een antwoord is verstuurd, verdwijnt de thread een paar dagen uit je inbox onder het label Gesnoozed (3 dagen, tenzij de to-do iets anders aangeeft). Daarna komt de thread terug, of eerder als iemand antwoordt. Hij blijft nooit weg tot na de deadline van de to-do: de thread is de werkdag ervoor terug. Als de deadline vandaag is, blijft de thread in je inbox. Dit staat in het controlescherm voordat je verstuurt. Dat is jouw mailbox: een antwoord waarin alleen wordt beloofd dat het werk wordt gedaan, laat de to-do open.

Reageer hier één keer op een rechtstreekse e-mail van één persoonlijk Gmail-adres naar jouw adres, als je koppeling kan versturen. Gmail verstuurt de reactie als antwoord en die kan na bezorging niet meer worden ingetrokken. Bij groepsmail, blinde kopieën en beveiligde e-mail is er geen keuzelijst.

## Gmail koppelen

Op een gehoste Machine:

1. Open je installatiepagina op app.themachine.computer/setup.
2. Druk onder **E-mail en agenda** op **Google koppelen** en log in. Op het Google-scherm staat Salesflare, de maker van The Machine.
3. Gmail en Google Calendar worden samen gekoppeld.

Heb je je met Google geregistreerd en op dat scherm Gmail en Calendar toegestaan? Dan worden ze automatisch gekoppeld. E-mail wordt alleen met jouw toestemming verstuurd.

Je kunt dit ook doen via het dashboard: **Koppelingen**, **E-mail**, kies Gmail en druk op **Inloggen met Google**. Daarna ga je terug naar het dashboard.

Op je eigen computer, zodra die [aan je account is gekoppeld](friends.md#a-machine-on-your-own-computer):

1. Open in het dashboard **Koppelingen**, daarna **E-mail**, en kies Gmail.
2. Druk op **Inloggen met Google** en log in op het tabblad dat wordt geopend. Gmail en Google Calendar worden samen gekoppeld.

Door de koppeling wordt de Machine aan je account gekoppeld. Voor Gmail moet je nog steeds apart inloggen bij Google. Staat er bij een Gmail-koppeling **Nog niet ingesteld**, druk dan op **Gmail koppelen** om toegang te geven. Tot die tijd wacht de koppeling en telt die niet als een mislukte synchronisatie.

Niet gekoppeld, of gebruik je je eigen Google OAuth-client? Open daar **Je eigen app gebruiken** of voer `assistant connect gmail` uit. Druk op **Google openen**, log in en plak daarna het adres waar Google je naartoe stuurt. Google Calendar voor hetzelfde adres wordt ook gekoppeld.

Een Google Workspace-beheerder moet de app mogelijk eerst toestaan in de Admin-console.

## Gmail verwijderen

- Op een gehoste Machine: druk naast het adres op je installatiepagina op **Ontkoppelen**. Gmail en Calendar worden dan voor dat adres ontkoppeld en je Machine vergeet de login. Je andere Machines behouden hun koppeling. Via **Ontkoppelen ↗** bij Koppelingen in het dashboard ga je naar die pagina. Met **Opnieuw koppelen** log je daar opnieuw in zonder het dashboard te verlaten.
- Op je eigen computer: open **Koppelingen**, open Gmail en kies **Details** en daarna **Ontkoppelen**. Gmail wordt dan niet meer gelezen. Wat al is binnengehaald, blijft staan. Als niets anders die Google-login gebruikt, wordt die vergeten. Je andere Machines behouden hun koppeling.

## Gmail verwijderen uit Google

Open in je Google-account Beveiliging, daarna Je verbindingen met apps en services van derden, en verwijder Salesflare (Inloggen met Google of gehost) of je eigen app.
