---
title: Live praten
area: cards
summary: Een gesproken gesprek met The Machine over een to-do, met de stem van OpenAI. Het werkt in de chat van de to-do en verstuurt een concept pas nadat je ermee hebt ingestemd.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 30b3d0a0ded33ef8
---
## Een gesprek starten

Tik in de chat van een to-do op de golf naast de microfoon en geef toestemming voor de microfoon als daarom wordt gevraagd. Praat zodra de balk **Live** aangeeft, net als tijdens een telefoongesprek. The Machine antwoordt hardop. Praat erdoorheen om te onderbreken.

The Machine kent deze to-do: de berichten, het concept en de chat. Ook kan hij je andere to-do's opzoeken. Zeg "markeer dit als gedaan", "snooze tot morgen om 9 uur" of "niet nodig" en hij voert het uit. Zeg direct daarna "nee, niet dat" om het ongedaan te maken. Tijden volgen de tijdzone van je [Werkuren](work-hours.md).

The Machine luistert in de taal van de app en in de talen die je browser opgeeft. Op hoesten, lawaai en andere talen komt geen antwoord en die verschijnen niet in het transcript.

Op de balk staan **Dempen** en **Beëindigen**. Zeg gedag en het gesprek wordt automatisch beëindigd. Een gesprek duurt maximaal 10 minuten. Tijdens de laatste minuut zie je een aftelling. Start opnieuw om verder te gaan.

## Praten over al je to-do's

Tik op **Praten** in de zijbalk, of in het menu op je telefoon. The Machine vertelt hoeveel to-do's er zijn en neemt de to-do's onder **Voor jou** één voor één door, in de volgorde van je lijst. Hij vertelt wanneer een to-do met de status **Aan het voorbereiden…** klaar is.

Praten heeft een eigen pagina: de to-do waar je mee bezig bent staat bovenaan, samen met het concept en **Chat openen**.

Vraag om een concept voor te lezen, aan te passen, te snoozen, als gedaan te markeren of door te gaan naar de volgende to-do. Wat je over een to-do zegt, komt in de chat ervan. Bij een pauze vertelt The Machine over nieuwe to-do's. Zeg "voeg een to-do toe om..." om er een toe te voegen zonder je plek kwijt te raken.

Bij het opruimen van spam of nieuwsbrieven noemt The Machine elke e-mail in een paar woorden en vraagt hij wat ermee moet gebeuren. Antwoord zoals je tegen iemand zou praten: "allemaal spam", "bewaar de tweede" of "overslaan" om de e-mail te laten staan. Hij herhaalt je keuzes en bewaart ze pas na een duidelijke bevestiging, bijvoorbeeld met **Keuzes bewaren**. Daarvoor verandert er niets.

Een stap die hij niet met je stem kan uitvoeren, zoals Behouden of Annuleren bij abonnementen, inloggen of een concept om te kopiëren, noemt hij iets waarvoor je het scherm nodig hebt. Daarna gaat hij verder. Als gedaan markeren en snoozen kan wel.

Vraag naar een persoon, organisatie, project, meeting of belofte. The Machine zoekt het op en laat het zien. Hij kan voorlezen wat er vlak voor en na een bericht is gezegd, of berichten sorteren op afzender en tijd. Ook kan hij to-do's afwijzen, hernoemen of opnieuw openen, ook to-do's onder **Gedaan / afgewezen**. Voor al het andere geeft hij de vraag door aan de chat van een nieuwe to-do en vertelt hij je het antwoord.

The Machine onthoudt je eerdere gesprekken met hem. Vraag "wat heb ik over de offsite besloten?" en hij vertelt het je, inclusief wanneer je dat zei. Alleen Praten in de zijbalk kan dit.

Je kunt intussen andere pagina's bekijken: de balk blijft onderaan staan en met **Praten** ga je terug. Dit gesprek duurt maximaal 30 minuten. Op computers en Android gaat het op de achtergrond door. Op iPhone stopt het als de app niet meer in beeld is.

Als je de pagina opnieuw laadt of sluit, wordt Praten beëindigd. Staat het gesprek nog open op een ander apparaat, kies dan **Daar stoppen en hier starten**.

## Op je horloge

Op een gekoppeld Wear OS-horloge start **Praten** op het hoofdscherm, de tegel **Praten** of de assistentknop die je lang ingedrukt houdt op het horloge (na de [directe antwoorden](wear-os.md#instant-answers)) de volledige versie van Praten uit de zijbalk. The Machine loopt één voor één de to-do's onder **Voor jou** door, behandelt concepten en zoekopdrachten, haalt eerdere gesprekken op en voert "doe het" en "een bug melden" uit. Als je een to-do op het horloge opent, kun je ook **Praten** kiezen om alleen die to-do te bespreken.

De audio gebruikt de microfoon en luidspreker van het horloge, of verbonden Bluetooth-oordopjes als die beschikbaar zijn. De livesessie loopt via de gekoppelde telefoonapp. Is de telefoon niet verbonden, dan meldt het horloge **Telefoon niet verbonden** en start het gesprek niet.

Praten op het horloge telt niet als een concept op het scherm bekijken. Wil je er zelf een lezen, open het dan op je telefoon of computer.

Versturen werkt volgens precies dezelfde regels: concepten worden volledig voorgelezen, inclusief elke Cc, Bcc, onderwerpregel, elk bestand en alle tekst. Je moet duidelijk bevestigen, **Ongedaan maken** telt af op het horlogescherm en via je stem, en concepten die te lang zijn, wachten tot je het scherm gebruikt. Op het horloge zie je **Live**, de huidige to-do, **Dempen**, **Beëindigen** en de aftelling van de laatste minuut. Het gesprek gaat door als het scherm uit is en eindigt wanneer je gedag zegt. Bekijk de [Wear OS-app voor horloges](wear-os.md).

## Vraag om iets te doen en verstuur met bevestiging

Vraag bijvoorbeeld "schrijf een antwoord waarin je zegt dat donderdag goed uitkomt". The Machine geeft je verzoek door aan de chat van de to-do, alsof je het zelf hebt getypt. De chat volgt de gebruikelijke regels.

De chat kan ook dingen opzoeken, zoals de openingstijden van een winkel. Je ziet dat hij bezig is en kunt ondertussen blijven praten. Als het antwoord klaar is, vertelt The Machine je het antwoord en waar hij het heeft gevonden.

Zeg het als je een concept wilt versturen. The Machine leest het voor, inclusief de ontvangers, elke Cc en Bcc, het onderwerp, eventuele bestanden en de tekst, en vraagt bijvoorbeeld: "Dit antwoord per e-mail naar Sam versturen?". Je telefoon kan gewoon in je zak blijven. Geef duidelijk toestemming, bijvoorbeeld "ja, verstuur maar", en het concept wordt verstuurd.

- The Machine verstuurt precies het concept dat hij heeft voorgelezen. Als hij een persoon, Cc of Bcc, bestand, bedrag, "niet" of de bestemming van een link heeft weggelaten, wordt er niets verstuurd en vertelt hij wat hij heeft gemist. Als dat twee keer gebeurt, wacht het concept op je op het scherm. Als het concept verandert, leest The Machine het opnieuw voor en vraagt hij opnieuw om toestemming.
- Een concept dat te lang is om hardop voor te lezen (meer dan 4.000 tekens of meer dan 20 personen) wacht op je op het scherm. Als je niet binnen 3 minuten antwoordt, verloopt de vraag.
- Zonder duidelijke bevestiging wordt er niets verstuurd.
- Een concept dat je al hebt gezien of gehoord, wordt niet opnieuw voorgelezen. The Machine vraagt alleen bijvoorbeeld: "Versturen naar Pat?".
- Hetzelfde geldt voor andere stappen van een to-do, zoals afspraken toevoegen, mensen uitnodigen of een Linear-issue wijzigen. Praten vertelt wat er gaat gebeuren. Met één bevestiging kun je meerdere stappen goedkeuren.
- Vraag "wat heb ik verstuurd?" en The Machine leest het verzonden bericht voor.
- Voor sommige dingen heb je nog steeds het scherm nodig, zoals inloggen, een formulier versturen of iets overdragen aan een teamgenoot. Praten vertelt dat eerst. De knop staat op de kaart.
- Zeg "verstuur alle klaargezette items" en The Machine noemt iedereen in één vraag. Met één bevestiging verstuurt hij ze allemaal.
- Na je bevestiging toont Praten **Ongedaan maken** met een aftelling. Tik erop of zeg "ongedaan maken" of "wacht".
- Na het versturen zegt Praten "Verstuurd." en toont de to-do **Verstuurd naar** die persoon, met het tijdstip. Als het versturen is mislukt, vertelt Praten waarom. Vraag op elk moment "is het verstuurd?": The Machine controleert het en gokt nooit.

Tik op **Goedkeuren** werkt ook.

Zeg "doe het" om The Machine aan de to-do te laten beginnen, net als met **Doe het**. Zeg "een bug melden" om een bugrapport te versturen, net als met **Een bug melden** in Help.

## Een stem kiezen

Kies in **Instellingen**, **Algemeen**, onder **Spraakinvoer** een **Stem** en tik op afspelen om die te horen. **Cedar** is de standaardstem. De Cove-stem van ChatGPT is niet beschikbaar.

## Een verslag in de chat

Alles wat er wordt gezegd, komt in de chat van de to-do onder de regel **Live gepraat**, zodat je het later kunt teruglezen.

**Oefenen met je stem** bij een meetingbriefing (een vroege preview die standaard uitstaat) is de uitzondering: je oefent met een nagebootste gesprekspartner. Er wordt niets bewaard en er kan niets worden opgezocht of verstuurd ([Agenda](calendar.md)).

## Wat je nodig hebt

Praten live gebruikt de stem van OpenAI. Je Machine heeft dus een van deze twee dingen nodig:

- Een login voor ChatGPT: inbegrepen bij abonnementen waarin deze functie beschikbaar is.
- Een OpenAI API-sleutel: OpenAI brengt kosten per minuut in rekening en de balk vermeldt dat. Als je beide hebt, gebruikt je Machine de sleutel.

Bij **Instellingen**, **Algemeen**, **Spraakinvoer** zie je of Praten live klaar is. Zonder OpenAI wordt de golf niet weergegeven. Je audio gaat rechtstreeks vanuit je browser naar OpenAI.

## Als het niet werkt

- **De microfoon is geblokkeerd**: geef deze site toestemming voor de microfoon via de instellingen van je browser.
- **De microfoon staat uit voor The Machine**: zet hem in de desktopapp aan via de instellingen van je computer. Op een Mac: Systeeminstellingen, Privacy en beveiliging, Microfoon.
- **De microfoon kan niet worden gestart**: mogelijk gebruikt een andere app de microfoon. Sluit die app en probeer het opnieuw.
- **Praten live kan niet worden gestart**: controleer je login voor ChatGPT of je OpenAI-sleutel en probeer het opnieuw.
- **Het starten van Praten duurt te lang**, of de AI op je Machine **antwoordt niet**: probeer het over een minuut opnieuw.
- **Praten live heeft de verbinding verloren**: start opnieuw. Wat er is gezegd, blijft in de chat staan.
- The Machine zegt dat hij je niet kan verstaan: controleer je microfoon of typ in de chat.
