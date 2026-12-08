---
title: Gmail
area: connections
summary: Leest je e-mail en maakt conceptantwoorden in jouw stijl. Versturen gebeurt pas nadat je toestemming geeft.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: e7ded62932a048af
---
## Wat de Machine leest

Al je e-mail: de laatste 7 dagen wanneer je Gmail koppelt, en daarna alle nieuwe berichten, inkomend en uitgaand. Nieuwe e-mail staat binnen ongeveer een minuut op je Machine. Ook e-mail die je verstuurt telt mee, zodat hij leert hoe je schrijft en wat je hebt beloofd.

Promoties, nieuwsbrieven en e-mail uit Updates en Forums worden eerst snel bekeken: de afzender, het onderwerp en een paar woorden, vaak meerdere tegelijk. Als een bericht belangrijk is, wordt het helemaal gelezen en kan het een to-do worden. Er wordt niets overgeslagen zonder het te bekijken.

## Wat de Machine kan versturen

Een e-mail vanuit een to-do, maar alleen nadat je toestemming geeft. **Doe het** maakt een concept. **Nakijken en versturen** opent het concept zodat je het kunt bewerken. Er wordt pas iets verstuurd nadat je op **Nu versturen** drukt. **Inloggen met Google** vraagt Google ook om toestemming om e-mail te versturen. Gebruik je je eigen app op je eigen computer, dan is de login alleen-lezen totdat je zelf de mogelijkheid om te versturen toevoegt.

Bij **Van** in het controlescherm staat een keuzemenu als Gmail toestaat dat deze mailbox e-mail verstuurt als een alias van jou (een alias met **Van mij** in Instellingen, [Je adressen](settings.md#your-addresses)). Een antwoord op e-mail die naar die alias is gestuurd, wordt vanaf die alias verstuurd. Nieuwe e-mail wordt verstuurd vanaf het adres van je mailbox. Vlak voor het versturen wordt het nogmaals aan Gmail gevraagd. Als Gmail het adres niet bevestigt, wordt er niets verstuurd.

Een antwoord komt in de thread van de e-mail waarop je reageert. Als het antwoord wordt verstuurd vanaf een andere mailbox dan die waarin de e-mail is binnengekomen, staat dat op de to-do voordat je het verstuurt. Het antwoord komt nog steeds in hun thread terecht.

Nadat een antwoord is verstuurd, verdwijnt de thread een paar dagen uit je inbox onder het label Gesnoozed (3 dagen, tenzij de to-do iets anders aangeeft). Daarna komt hij terug, of eerder als iemand antwoordt. De thread blijft nooit weg tot na de deadline van de to-do: hij komt de werkdag ervoor terug. Is de deadline vandaag, dan blijft hij in je inbox. Dat staat in het controlescherm voordat je het verstuurt. Dit geldt voor je mailbox: een antwoord dat alleen belooft het werk te doen, laat de to-do openstaan.

## Gmail koppelen

Op een gehoste Machine:

1. Open je installatiepagina op app.themachine.computer/setup.
2. Druk onder **E-mail en agenda** op **Google koppelen** en log in. Op het scherm van Google staat Salesflare, de maker van The Machine.
3. Gmail en Google Calendar worden tegelijk gekoppeld.

Heb je een account gemaakt met Google en Gmail en Calendar op dat scherm toegestaan? Dan worden ze automatisch gekoppeld. Er wordt pas iets verstuurd als je op Versturen drukt.

Of ga in het dashboard naar **Koppelingen**, **E-mail**, kies Gmail en druk op **Inloggen met Google**. Als je klaar bent, keer je terug naar het dashboard.

Op je eigen computer, nadat die [aan je account is gekoppeld](friends.md#a-machine-on-your-own-computer):

1. Open in het dashboard **Koppelingen**, ga naar **E-mail** en kies Gmail.
2. Druk op **Inloggen met Google** en log in op het tabblad dat wordt geopend. Gmail en Google Calendar worden tegelijk gekoppeld.

Is de computer niet gekoppeld, of gebruik je je eigen Google OAuth-client? Open dan **Je eigen app gebruiken** of voer `assistant connect gmail` uit. Druk op **Google openen**, log in en plak daarna het adres waar Google je naartoe stuurt. Google Calendar voor hetzelfde adres wordt ook gekoppeld.

Een Google Workspace-beheerder moet de app mogelijk eerst toestaan in de Admin-console.

## Gmail verwijderen

- Op een gehoste Machine: druk op **Ontkoppelen** naast het adres op je installatiepagina. Gmail en Calendar worden voor dat adres ontkoppeld en je Machine vergeet de login. Je andere Machines behouden hun login. Via **Ontkoppelen ↗** bij Koppelingen ga je daarheen. Met **Opnieuw koppelen** log je daar opnieuw in zonder het dashboard te verlaten.
- Op je eigen computer: ga naar **Koppelingen**, open Gmail, kies **Details** en druk op **Ontkoppelen**. De Machine leest geen nieuwe e-mail meer. Wat al is binnengekomen, blijft staan. Als die Google-login nergens anders meer voor wordt gebruikt, vergeet de Machine hem. Je andere Machines behouden hun login.

## Gmail verwijderen uit Google

Open in je Google Account Beveiliging, ga naar Je koppelingen met apps en services van derden en verwijder Salesflare (Inloggen met Google of gehost) of je eigen app.
