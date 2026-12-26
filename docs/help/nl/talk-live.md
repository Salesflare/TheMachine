---
title: Live praten
area: cards
summary: Een gesproken gesprek met The Machine over een to-do, met de stem van OpenAI. Het werkt in de chat van de to-do en verstuurt een concept pas nadat je daar ja op zegt.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: f6249e74b461e3b2
---
## Een gesprek starten

Tik in de chat van een to-do op de golf naast de microfoon en geef toegang tot de microfoon als daarom wordt gevraagd. Zodra de balk **Live** aangeeft, kun je praten alsof je aan het bellen bent. The Machine antwoordt hardop. Praat erdoorheen om hem te onderbreken.

Hij kent deze to-do: de berichten, het concept en de chat. Ook kan hij je andere to-do's opzoeken. Zeg bijvoorbeeld ‘markeer deze als gedaan’, ‘snooze tot morgen om 9 uur’ of ‘niet nodig’, en hij doet het. Zeg meteen daarna ‘nee, niet die’ om het ongedaan te maken. Tijden volgen de tijdzone van je [Werkuren](work-hours.md).

Hij luistert in de taal van de app en in de talen die je browser vermeldt. Op een gehoste Machine met de nieuwere stem spreekt hij één taal: de taal die is ingesteld bij Spraakinvoer, of anders de taal van de app. Vraag om een andere taal en hij schakelt over. Hoesten, lawaai en andere talen krijgen geen antwoord en komen niet in het transcript.

De balk bevat **Dempen** en **Beëindigen**. Zeg gedag en het gesprek eindigt vanzelf. Een gesprek duurt maximaal 10 minuten, met een aftelling in de laatste minuut. Start opnieuw om verder te gaan.

## Praat over al je to-do's

Tik op **Praten** in de zijbalk (op een telefoon vind je dit in het menu). The Machine vertelt hoeveel to-do's er klaarstaan en neemt de to-do's onder **Voor jou** een voor een door, in de volgorde van je lijst. Hij laat weten wanneer een to-do met de status **Aan het voorbereiden…** klaar is.

Praten heeft een eigen pagina: de to-do waar hij mee bezig is staat bovenaan, met het concept en **Chat openen**. Terwijl je Machine aan die to-do werkt, zie je de robot onderaan, met daaronder wat hij doet, zoals ‘Het concept schrijven’.

Vraag hem een concept voor te lezen, aan te passen, te snoozen, als gedaan te markeren of naar de volgende te gaan. Wat je over een to-do zegt, komt in de chat ervan terecht. Tijdens een pauze vertelt hij over nieuwe to-do's. Zeg ‘voeg een to-do toe om...’ om er een toe te voegen zonder je plek kwijt te raken.

Bij het opruimen van spam of nieuwsbrieven noemt hij elke e-mail in een paar woorden en vraagt hij wat hij ermee moet doen. Antwoord zoals je tegen iemand zou antwoorden: ‘allemaal spam’, ‘bewaar de tweede’ of ‘overslaan’ om die te laten staan. Hij leest je keuzes voor en slaat ze pas op nadat je duidelijk ja hebt gezegd, bijvoorbeeld met **Keuzes bewaren**. Tot die tijd verandert er niets.

Een stap die hij niet met je stem kan uitvoeren, zoals **Behouden** of **Annuleren** bij abonnementen, inloggen of een concept dat je moet kopiëren, laat hij op het scherm uitvoeren en daarna gaat hij verder. Als gedaan markeren en snoozen werken wel.

Vraag naar een persoon, organisatie, project, meeting of belofte en hij zoekt die op en laat die zien. Hij kan voorlezen wat er vlak voor of na een bericht kwam, of berichten opsommen op afzender en tijdstip. Hij kan ook to-do's afwijzen, hernoemen of opnieuw openen, ook to-do's onder **Gedaan / afgewezen**. Voor al het andere geeft hij je vraag door aan de chat van een nieuwe to-do en vertelt hij je het antwoord.

Hij onthoudt eerdere gesprekken met je. Vraag ‘wat heb ik over de offsite besloten?’ en hij vertelt het je, met wanneer je dat zei. Alleen Praten in de zijbalk kan dit.

Ondertussen kun je andere pagina's gebruiken: de balk blijft onderaan staan en **Praten** brengt je terug. Dit gesprek duurt maximaal 30 minuten. Op computers en Android gaat het op de achtergrond door. Op een iPhone stopt het zodra de app niet meer op het scherm staat.

Als je de pagina opnieuw laadt of sluit, eindigt Praten. Staat het nog open op een ander apparaat, kies dan **Daar stoppen en hier starten**.

## Op je horloge

Op een gekoppeld Wear OS-horloge start je het volledige Praten vanuit de zijbalk met **Praten** op het hoofdscherm, de tegel **Praten** of de assistentknop van het horloge (na de [directe antwoorden](wear-os.md#instant-answers)). Hij neemt de to-do's onder **Voor jou** een voor een door, behandelt concepten en zoekopdrachten, onthoudt eerdere gesprekken en voert opdrachten als ‘doe het’ en ‘een bug melden’ uit. Als je een to-do op het horloge opent, kun je ook **Praten** kiezen om alleen die to-do te bespreken.

Het geluid gaat via de microfoon en luidspreker van het horloge, of via verbonden Bluetooth-oordopjes als die zijn aangesloten. De livesessie draait in de app op de gekoppelde telefoon. Is de telefoon niet verbonden, dan zegt het horloge **Telefoon niet verbonden** en start het gesprek niet.

Praten op het horloge telt niet als een concept op het scherm bekijken. Wil je er zelf een lezen, open het dan op je telefoon of computer.

Versturen werkt precies hetzelfde: concepten worden volledig voorgelezen, met alle Cc's, Bcc's, het onderwerp, bestanden en tekst. Je moet duidelijk ja zeggen. **Ongedaan maken** telt af op het horlogescherm en met je stem. Te lange concepten blijven op het scherm staan. Op het horloge zie je **Live**, de huidige to-do, **Dempen**, **Beëindigen** en de aftelling van de laatste minuut. Het gesprek gaat door als het scherm uitstaat en eindigt als je gedag zegt. Bekijk de [Wear OS-app voor horloges](wear-os.md).

## Vraag iets en verstuur na een ja

Vraag om iets te doen, bijvoorbeeld ‘schrijf een antwoord waarin je zegt dat donderdag uitkomt’, en The Machine geeft het door aan de chat van de to-do alsof je het zelf hebt getypt. De chat volgt de gebruikelijke regels.

De chat kan ook dingen opzoeken, zoals de openingstijden van een winkel. Je ziet dat hij bezig is en kunt ondertussen blijven praten. Zodra het antwoord klaar is, vertelt The Machine je het antwoord en waar hij het heeft gevonden.

Zeg dat je een concept wilt versturen. The Machine leest het voor (de ontvangers, alle Cc's en Bcc's, het onderwerp, eventuele bestanden en de tekst) en vraagt bijvoorbeeld: ‘Dit antwoord per e-mail naar Sam versturen?’ Je telefoon kan gewoon in je zak blijven. Zeg duidelijk ja, bijvoorbeeld ‘ja, verstuur het’, en het concept wordt verstuurd.

- Hij verstuurt precies het concept dat hij heeft voorgelezen. Als hij een persoon, Cc of Bcc, bestand, bedrag, ‘niet’ of de bestemming van een link heeft overgeslagen, wordt er niets verstuurd en vertelt hij wat hij heeft gemist. Mist hij iets twee keer, dan blijft het concept op het scherm staan. Verandert het concept, dan leest hij het opnieuw voor en vraagt hij opnieuw om bevestiging.
- Een concept dat te lang is om hardop voor te lezen (meer dan 4.000 tekens of meer dan 20 personen), blijft op het scherm staan. Een vraag waarop je niet binnen 3 minuten antwoordt, vervalt.
- Zonder duidelijk ja wordt er niets verstuurd.
- Een concept dat je al hebt gezien of gehoord, wordt niet opnieuw voorgelezen. Hij vraagt alleen bijvoorbeeld: ‘Naar Pat versturen?’.
- Hetzelfde geldt voor andere stappen van een to-do, zoals afspraken toevoegen, mensen uitnodigen of een Linear-issue aanpassen. Praten vertelt wat er gaat gebeuren; met één keer ja zeggen kun je meerdere stappen goedkeuren.
- ‘Wat heb ik verstuurd?’ laat het verstuurde bericht voorlezen.
- Voor sommige dingen heb je nog steeds het scherm nodig, zoals inloggen, een formulier indienen of iets overdragen aan een teamgenoot. Praten laat dit eerst weten en de knop staat op de bijbehorende kaart.
- Zeg ‘verstuur alle klaargezette items’ en hij noemt iedereen in één vraag. Met één keer ja zeggen verstuurt hij ze allemaal.
- Na je akkoord toont Praten **Ongedaan maken** met een aftelling. Tik erop of zeg ‘ongedaan maken’ of ‘wacht’.
- Na het versturen zegt Praten ‘Verstuurd.’ en toont de to-do **Verstuurd naar** die persoon, met het tijdstip. Ging er iets mis, dan vertelt Praten waarom. Vraag op elk moment ‘is het verstuurd?’: hij controleert het en gokt niet.

Tik op **Goedkeuren** kan ook.

Zeg ‘doe het’ om The Machine aan de to-do te laten beginnen, net als met **Doe het**. Zeg ‘een bug melden’ om een bugrapport te versturen, net als met **Een bug melden** in Help.

## Een stem kiezen

Kies in **Instellingen**, onder **Algemeen** en **Spraakinvoer**, een **Stem** en tik op afspelen om hem te horen. **Cedar** is de standaardstem. De stem Cove van ChatGPT is niet beschikbaar.

## Een verslag in de chat

Alles wat je zegt, komt onder de regel **Live gepraat** in de chat van de to-do te staan, zodat je het later kunt teruglezen.

**Oefenen met je stem** bij een meetingbriefing (een vroege preview die standaard uitstaat) is een uitzondering: je oefent met een gesimuleerde andere persoon. Er wordt niets opgeslagen en er kan niets worden opgezocht of verstuurd ([Agenda](calendar.md)).

## Wat je nodig hebt

Op een Machine die we hosten, werkt Live praten met elke AI. Je krijgt 60 minuten per maand.

- De eerste keer vraagt hij of je stem naar Microsoft Azure mag worden gestuurd.
- Bij **Instellingen**, **Algemeen**, **Spraakinvoer** zie je hoeveel minuten je nog hebt. Praten waarschuwt je als er nog 10 minuten over zijn.
- Op de 1e krijg je nieuwe minuten. Tot die tijd kun je de microfoon in een chat blijven gebruiken.
- Met je eigen OpenAI API-sleutel gaat Praten door zodra de minuten op zijn. OpenAI rekent per minuut af en de balk laat dat weten.

Op je eigen computer heeft je Machine een van deze dingen nodig:

- Een ChatGPT-login: inbegrepen bij abonnementen die dit aanbieden.
- Een OpenAI API-sleutel: OpenAI rekent per minuut af en de balk laat dat weten. Als je beide hebt, gebruikt je Machine de sleutel.

Bij **Instellingen**, **Algemeen**, **Spraakinvoer** zie je of Live praten klaar is. Zonder OpenAI wordt de golf niet weergegeven. Na een herstart of een nieuwe login kan het een minuut of twee duren voordat die terugkomt. Je audio gaat vanuit je browser rechtstreeks naar OpenAI, of naar Microsoft Azure voor de inbegrepen minuten.

## Als het niet werkt

- **De microfoon is geblokkeerd**: geef deze site toegang tot de microfoon via de instellingen van je browser.
- **De microfoon staat uit voor The Machine**: zet hem in de desktopapp aan via de instellingen van je computer. Op een Mac: Systeeminstellingen, Privacy en beveiliging, Microfoon.
- **De microfoon kon niet starten**: een andere app gebruikt hem misschien. Sluit die app en probeer het opnieuw.
- **Live praten kon niet starten**: controleer je ChatGPT-login of OpenAI-sleutel en probeer het opnieuw.
- **Praten duurde te lang om te starten** of de AI op je Machine **antwoordt niet**: probeer het over een minuut opnieuw.
- **Live praten heeft de verbinding verloren**: start opnieuw. Wat je hebt gezegd, blijft in de chat staan.
- Hij zegt dat hij je niet kan verstaan: controleer je microfoon of typ in de chat.
