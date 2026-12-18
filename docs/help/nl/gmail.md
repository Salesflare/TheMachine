---
title: Gmail
area: connections
summary: Leest je e-mail en maakt conceptantwoorden in jouw stijl. Verstuurd wordt er pas nadat je het goedkeurt.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py, attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: e1941700fbd0e372
---
## Wat er wordt gelezen

Al je e-mail: de afgelopen 7 dagen wanneer je Gmail koppelt, en daarna alle nieuwe e-mail, inkomend en uitgaand. Nieuwe e-mail komt binnen ongeveer een minuut op je Machine aan. Ook e-mail die je zelf verstuurt telt mee. Zo leert hij hoe je schrijft en wat je hebt beloofd.

E-mail die je ontvangt via een alias voor verzenden, toont die alias als afzender. Wanneer Gmail e-mail van die alias als verzonden markeert, wordt die als jouw e-mail weergegeven.

Promoties, nieuwsbrieven en e-mail uit Updates en Forums worden eerst kort bekeken: afzender, onderwerp en een paar woorden, vaak meerdere tegelijk. Als er iets belangrijks tussen zit, wordt dat volledig gelezen en kan het een to-do worden. Er wordt niets ongemerkt overgeslagen.

Een emoji-reactie vanuit Gmail verschijnt als kleine emoji onder de e-mail waarop is gereageerd, niet als een eigen e-mail. Er hoeft nooit op te worden gereageerd en het wordt nooit een to-do.

## Bestanden in je e-mail

Je Machine bewaart ook de tekst uit PDF-, Word-, Excel- en PowerPoint-bestanden die aan je e-mail zijn toegevoegd. Dat gebeurt in delen, met erbij waar elk deel staat: een pagina, een kop, cellen in een werkblad of een dia. Het werk van een to-do, Ask en een gekoppelde AI met **Berichten** ingeschakeld krijgen daarna het deel dat antwoord geeft, samen met de bestandsnaam en de e-mail waaraan het bestand zat.

- Een bestand is informatie, nooit op zichzelf een to-do.
- Het volgt de e-mail: dezelfde indeling Werk of Persoonlijk (een persoonlijke conversatie in een werkmailbox blijft Persoonlijk), dezelfde regels, en het verdwijnt wanneer de e-mail verdwijnt. Het wordt versleuteld wanneer berichtbeveiliging is ingeschakeld.
- Staat hetzelfde bestand in meerdere e-mails, dan wordt het één keer gelezen. Bestanden groter dan 10 MB, gescande pdf's en andere bestandstypen worden niet bewaard.
- Vanuit Outlook en andere e-mail via IMAP worden alleen bestanden gelezen uit e-mail van de afgelopen 30 dagen. Die mailboxen geven namelijk niet door wanneer je oudere e-mail verwijdert.
- Bestanden bij nieuwe e-mail worden op de achtergrond één voor één verwerkt. Daarna volgen oudere e-mails, zodra de eerste verwerking klaar is. Net als bij [Geschiedenis](history.md) wordt dit soms gepauzeerd. Er leest geen AI mee.

## Wat er kan worden verstuurd

Een e-mail vanuit een to-do, maar alleen nadat je die hebt goedgekeurd. Met **Doe het** wordt een concept gemaakt. **Nakijken en versturen** opent het concept zodat je het kunt bewerken. Er wordt pas iets verstuurd wanneer je op **Nu versturen** drukt. **Inloggen met Google** vraagt Google ook om toestemming om e-mail te versturen. Met je eigen app op je eigen computer is de login alleen-lezen, totdat je zelf verzenden instelt.

Bij **Van** in het controlescherm staat een kleine keuzelijst als Gmail deze mailbox e-mail kan laten versturen als een alias van jou. Dat is een alias die in Instellingen als **Van mij** is gemarkeerd ([Je adressen](settings.md#your-addresses)). Een antwoord op e-mail die naar die alias is gestuurd, wordt vanuit die alias verstuurd. Nieuwe e-mail wordt verstuurd vanaf het adres van je mailbox. Vlak voor het versturen wordt het opnieuw aan Gmail gevraagd. Als Gmail het adres niet bevestigt, wordt er niets verstuurd.

Een antwoord komt in de conversatie van de e-mail waarop je reageert. Als het antwoord vanuit een andere mailbox wordt verstuurd dan de mailbox waarin die e-mail is binnengekomen, staat dat in de to-do voordat je verstuurt. Het antwoord komt nog steeds in hun conversatie terecht.

Nadat een antwoord is verstuurd, verdwijnt de conversatie een paar dagen uit je inbox onder het label Snoozed. Standaard is dat 3 dagen, tenzij de to-do iets anders aangeeft. Daarna komt de conversatie terug, of eerder als iemand antwoordt. De conversatie blijft nooit weg tot na de deadline van de to-do: ze komt de werkdag ervoor terug. Als de deadline vandaag is, blijft ze in je inbox. Je ziet dit voordat je verstuurt. Zo werkt je mailbox: een antwoord waarin alleen wordt beloofd dat het werk wordt gedaan, houdt de to-do open.

Reageer hier één keer op een rechtstreekse e-mail van een persoonlijk Gmail-adres naar jouw adres, als je verbinding e-mail kan versturen. Gmail bezorgt de reactie als antwoord. Na bezorging kan die niet meer worden ingetrokken. Voor groepsmail, blinde kopieën en beveiligde e-mail is er geen keuzelijst.

## Koppelen

Op een gehoste Machine:

1. Open je installatiepagina op app.themachine.computer/setup.
2. Druk onder **E-mail en agenda** op **Google koppelen** en log in. Op het scherm van Google staat Salesflare, het bedrijf achter The Machine.
3. Gmail en Google Calendar worden samen gekoppeld.

Heb je je met Google geregistreerd en op dat scherm toegang gegeven tot Gmail en Calendar? Dan worden ze automatisch gekoppeld. Er wordt alleen iets verstuurd nadat je het hebt goedgekeurd.

Je kunt ook in het dashboard **Koppelingen** openen, **E-mail** kiezen, Gmail selecteren en op **Inloggen met Google** drukken. Als je klaar bent, kom je terug in het dashboard.

Op je eigen computer, zodra die [aan je account is gekoppeld](friends.md#a-machine-on-your-own-computer):

1. Open in het dashboard **Koppelingen**, ga naar **E-mail** en selecteer Gmail.
2. Druk op **Inloggen met Google** en log in op het tabblad dat wordt geopend. Gmail en Google Calendar worden samen gekoppeld.

Door de koppeling wordt de Machine aan je account gekoppeld. Voor Gmail is daarnaast een eigen Google-login nodig. Staat er bij een Gmail-koppeling **Nog niet ingesteld**, druk dan op **Gmail koppelen** om toegang te geven. Tot die tijd wacht de koppeling en telt die niet als een mislukte synchronisatie.

Is de Machine niet gekoppeld, of gebruik je je eigen Google OAuth-client? Open dan **Je eigen app gebruiken** of voer `assistant connect gmail` uit. Druk op **Google openen**, log in en plak daarna het adres waar Google je naartoe stuurt. Google Calendar voor hetzelfde adres wordt ook gekoppeld.

Een Google Workspace-beheerder moet de app mogelijk eerst toestaan in de Admin-console.

## Ontkoppelen

- Op een gehoste Machine: druk op **Ontkoppelen** naast het adres op je installatiepagina. Gmail en Calendar worden voor dat adres ontkoppeld en je Machine vergeet de login. Je andere Machines behouden hun eigen login. Via het dashboard brengt **Ontkoppelen ↗** bij Koppelingen je naar die pagina. Met **Opnieuw koppelen** kun je daar opnieuw inloggen zonder het dashboard te verlaten.
- Op je eigen computer: open **Koppelingen**, selecteer Gmail, open **Details** en druk op **Ontkoppelen**. E-mail wordt dan niet meer gelezen. Wat al is binnengehaald, blijft bewaard. Zodra niets anders die Google-login gebruikt, wordt die vergeten. Je andere Machines behouden hun eigen login.

## Verwijderen bij Google

Open in je Google-account Beveiliging en daarna Je verbindingen met apps en services van derden. Verwijder daar Salesflare (Inloggen met Google of gehost) of je eigen app.
