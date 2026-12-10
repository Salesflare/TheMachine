---
title: Gmail
area: connections
summary: Leest je e-mail en maakt conceptantwoorden in jouw stijl. Verstuur pas een e-mail nadat je die hebt goedgekeurd.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: 4ed5381c46e23c62
---
## Wat wordt gelezen

Al je e-mail: de laatste 7 dagen wanneer je koppelt, daarna alle nieuwe e-mail, zowel inkomend als uitgaand. Nieuwe e-mail staat binnen ongeveer een minuut op je Machine. Ook e-mail die je verstuurt telt mee, zodat hij leert hoe je schrijft en wat je hebt beloofd.

E-mail die je ontvangt via een alias voor verzenden als, toont die alias als afzender. Wanneer Gmail e-mail via die alias als verzonden markeert, wordt die als van jou weergegeven.

Promoties, nieuwsbrieven en e-mail uit Updates en Forums worden eerst vluchtig bekeken: de afzender, het onderwerp en een paar woorden, vaak meerdere tegelijk. Als er iets belangrijks tussen zit, wordt die e-mail helemaal gelezen en kan die een to-do worden. Er wordt niets overgeslagen zonder het te bekijken.

Een emoji-reactie in Gmail wordt weergegeven als kleine emoji onder de e-mail waarop die reageert, niet als een aparte e-mail. Er hoeft nooit op te worden geantwoord en het wordt nooit een to-do.

## Wat er kan worden verstuurd

Een e-mail vanuit een to-do, en pas nadat je die hebt goedgekeurd. Met **Doe het** wordt een concept klaargezet. **Nakijken en versturen** opent het concept zodat je het kunt aanpassen. Er wordt pas iets verstuurd als je op **Nu versturen** drukt. Met **Inloggen met Google** vraag je Google ook toestemming om e-mail te versturen. Gebruik je je eigen app op je eigen computer, dan kun je na het inloggen alleen e-mail lezen. Zelf versturen kan nadat je dat hebt ingesteld.

Bij **Van** in het controlescherm staat een keuzemenu als Gmail toestaat dat deze mailbox e-mail verstuurt via een alias van jou (een alias die in Instellingen als **Van mij** is gemarkeerd, [Je adressen](settings.md#your-addresses)). Een antwoord op e-mail die via die alias binnenkwam, wordt vanaf die alias verstuurd. Nieuwe e-mail wordt verstuurd vanaf het adres van je mailbox. Vlak voor het versturen wordt het nogmaals aan Gmail gevraagd. Bevestigt Gmail het adres niet, dan wordt er niets verstuurd.

Een antwoord komt in de thread van de e-mail waarop je reageert. Als het antwoord vanuit een andere mailbox wordt verstuurd dan de mailbox waarin die e-mail is binnengekomen, staat dat in de to-do voordat je verstuurt. Het antwoord komt nog steeds in hun thread terecht.

Nadat een antwoord is verstuurd, verdwijnt de thread een paar dagen uit je inbox en krijgt die het label Gesnoozed (3 dagen, tenzij de to-do iets anders vermeldt). Daarna komt de thread terug, of eerder als iemand antwoordt. De thread blijft nooit weg tot na de deadline van de to-do: de werkdag ervoor staat die weer in je inbox. Is de deadline vandaag, dan blijft die in je inbox. Dat staat in het controlescherm voordat je verstuurt. Dit is je mailbox: als een antwoord alleen belooft het werk te doen, blijft de to-do open.

## Gmail koppelen

Op een gehoste Machine:

1. Open je installatiepagina op app.themachine.computer/setup.
2. Druk onder **Mail en agenda** op **Google koppelen** en log in. Op het scherm van Google staat Salesflare, de maker van The Machine.
3. Gmail en Google Calendar worden samen gekoppeld.

Heb je je met Google aangemeld en Gmail en Calendar op dat scherm toegestaan? Dan worden ze automatisch gekoppeld. Er wordt alleen iets verstuurd als je op Versturen drukt.

Of ga in het dashboard naar **Koppelingen**, **E-mail**, kies Gmail en druk op **Inloggen met Google**. Als je klaar bent, keer je terug naar het dashboard.

Op je eigen computer, nadat die [aan je account is gekoppeld](friends.md#a-machine-on-your-own-computer):

1. Open in het dashboard **Koppelingen**, ga naar **E-mail** en kies Gmail.
2. Druk op **Inloggen met Google** en log in op het tabblad dat wordt geopend. Gmail en Google Calendar worden samen gekoppeld.

Is je computer niet gekoppeld, of gebruik je je eigen Google OAuth-client? Open dan **Je eigen app gebruiken** of voer `assistant connect gmail` uit. Druk op **Google openen**, log in en plak daarna het adres waar Google je naartoe stuurt. Google Calendar voor hetzelfde adres wordt ook gekoppeld.

Een Google Workspace-beheerder moet de app mogelijk eerst toestaan in de beheerdersconsole.

## Gmail verwijderen

- Op een gehoste Machine: druk naast het adres op je installatiepagina op **Ontkoppelen**. Gmail en Calendar voor dat adres worden verwijderd en je Machine vergeet de login. Je andere Machines behouden hun eigen login. Via **Ontkoppelen ↗** bij Koppelingen in het dashboard ga je naar die pagina. Met **Opnieuw koppelen** kun je daar opnieuw inloggen zonder het dashboard te verlaten.
- Op je eigen computer: ga naar **Koppelingen**, open Gmail, kies **Details** en druk op **Ontkoppelen**. De e-mail wordt dan niet meer gelezen. Wat al is binnengehaald, blijft staan. Als niets anders die Google-login gebruikt, vergeet je Machine de login. Je andere Machines behouden hun eigen login.

## De app verwijderen bij Google

Open in je Google-account Beveiliging en daarna Je verbindingen met apps en services van derden. Verwijder Salesflare (Inloggen met Google of gehost) of je eigen app.
