---
title: Gmail
area: connections
summary: Leest je e-mail en maakt conceptantwoorden in jouw stijl. Versturen kan pas nadat je ze hebt goedgekeurd.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: 267a128db9a7acef
---
## Wat er wordt gelezen

Al je e-mail: de laatste 7 dagen zodra je koppelt, en daarna alle nieuwe berichten, zowel inkomende als uitgaande. Nieuwe e-mail staat binnen ongeveer een minuut op je Machine. Ook e-mail die je verstuurt telt mee, zodat hij leert hoe je schrijft en wat je hebt beloofd.

E-mail die je ontvangt via een verzendalias wordt weergegeven met die alias als afzender. Zodra Gmail e-mail van die alias als verzonden markeert, wordt die als jouw e-mail weergegeven.

Promoties, nieuwsbrieven en e-mail uit Updates en Forums worden eerst vluchtig bekeken: de afzender, het onderwerp en een paar woorden, vaak meerdere tegelijk. Als iets belangrijk is, wordt het volledig gelezen en kan het een to-do worden. Er wordt niets overgeslagen zonder het te bekijken.

Een emoji-reactie in Gmail verschijnt als kleine emoji onder de e-mail waarop wordt gereageerd, niet als een eigen e-mail. Er hoeft nooit op te worden gereageerd en het wordt nooit een to-do.

## Wat er kan worden verstuurd

Een e-mail vanuit een to-do, en alleen nadat je die hebt goedgekeurd. Met **Doe het** wordt een concept gemaakt. **Nakijken en versturen** opent het zodat je het kunt aanpassen. Er wordt pas iets verstuurd als je op **Nu versturen** drukt. **Inloggen met Google** vraagt Google ook toestemming om e-mail te versturen. Als je je eigen app op je eigen computer gebruikt, kan die na het inloggen alleen e-mail lezen. Versturen moet je zelf nog inschakelen.

Bij **Van** in het controlescherm staat een kleine keuzelijst als Gmail vanuit deze mailbox e-mail kan versturen via een alias van jou, zoals een alias die in **Instellingen**, [Je adressen](settings.md#your-addresses), is gemarkeerd met **Van mij**. Een antwoord op e-mail die via die alias is binnengekomen, wordt vanuit die alias verstuurd. Nieuwe e-mail wordt verstuurd vanuit het adres van je mailbox. Vlak voor het versturen wordt dit nogmaals aan Gmail gevraagd. Als Gmail het adres niet bevestigt, wordt er niets verstuurd.

Een antwoord komt in de thread van de e-mail waarop je reageert. Als het wordt verstuurd vanuit een andere mailbox dan die waarin de e-mail is binnengekomen, staat dat in de to-do voordat je het verstuurt. Het antwoord komt wel in hun thread terecht.

Nadat je een antwoord hebt verstuurd, verdwijnt de thread een paar dagen uit je inbox onder het label Gesnoozed (3 dagen, tenzij de to-do iets anders aangeeft). Daarna komt hij terug, of eerder als iemand antwoordt. De thread blijft nooit weg tot na de deadline van de to-do: hij staat de werkdag ervoor weer in je inbox. Als de deadline vandaag is, blijft hij in je inbox. Dat staat in het controlescherm voordat je verstuurt. Dit geldt voor jouw mailbox: als je antwoord alleen belooft dat je het werk doet, blijft de to-do open.

Reageer hier één keer op een rechtstreekse e-mail van één persoonlijk Gmail-adres naar jouw adres, als je koppeling kan versturen. Gmail verstuurt de reactie als antwoord en je kunt die niet meer intrekken zodra die is afgeleverd. Bij groepsmail, BCC's en beveiligde e-mail is er geen keuzelijst.

## Koppelen

Op een gehoste Machine:

1. Open je installatiepagina op app.themachine.computer/setup.
2. Druk onder **Mail en Agenda** op **Google koppelen** en log in. Op het scherm van Google staat Salesflare, de maker van The Machine.
3. Gmail en Google Agenda worden tegelijk gekoppeld.

Heb je je met Google aangemeld en Gmail en Agenda op dat scherm toestemming gegeven? Dan worden ze automatisch gekoppeld. Er wordt alleen iets verstuurd als je op Send drukt.

Of ga in het dashboard naar **Koppelingen**, **E-mail**, kies Gmail en druk op **Inloggen met Google**. Daarna keer je terug naar het dashboard.

Op je eigen computer, nadat die [aan je account is gekoppeld](friends.md#a-machine-on-your-own-computer):

1. Open in het dashboard **Koppelingen**, ga naar **E-mail** en kies Gmail.
2. Druk op **Inloggen met Google** en log in op het tabblad dat wordt geopend. Gmail en Google Agenda worden tegelijk gekoppeld.

Niet gekoppeld, of gebruik je je eigen Google OAuth-client? Open daar **Je eigen app gebruiken** of voer `assistant connect gmail` uit. Druk op **Google openen**, log in en plak daarna het adres waar Google je naartoe stuurt. Google Agenda voor hetzelfde adres wordt ook gekoppeld.

Een Google Workspace-beheerder moet de app mogelijk eerst toestaan in de beheerdersconsole.

## Koppeling verwijderen

- Op een gehoste Machine: druk op **Ontkoppelen** naast het adres op je installatiepagina. Gmail en Agenda worden dan voor dat adres ontkoppeld en je Machine vergeet de login. Je andere Machines houden hun koppelingen. Via **Ontkoppelen ↗** bij Koppelingen in het dashboard ga je naar die pagina. Met **Opnieuw koppelen** log je daar opnieuw in zonder het dashboard te verlaten.
- Op je eigen computer: ga naar **Koppelingen**, open Gmail, kies **Details** en druk op **Ontkoppelen**. Gmail wordt dan niet meer gelezen. Wat al is binnengehaald, blijft staan. Als niets anders die Google-login gebruikt, wordt die vergeten. Je andere Machines houden hun koppelingen.

## Verwijderen bij Google

Open in je Google-account Beveiliging, ga naar Je koppelingen met apps en services van derden en verwijder Salesflare (Inloggen met Google of gehost) of je eigen app.
