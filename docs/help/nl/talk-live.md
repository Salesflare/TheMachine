---
title: Live praten
area: cards
summary: Een gesproken gesprek met The Machine over een to-do, met de stem van OpenAI. Het werkt in de chat van de to-do. Een concept wordt pas verstuurd als je daar ja op zegt.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 99c9722a23f544dd
---
## Een gesprek beginnen

Tik in de chat van een to-do op de golf naast de microfoon en geef toegang tot je microfoon als daarom wordt gevraagd. Praat zodra de balk **Live** aangeeft, alsof je aan het bellen bent. The Machine antwoordt hardop. Praat erdoorheen om hem te onderbreken.

The Machine kent deze to-do: de berichten, het concept en de chat. Hij kan ook je andere to-do's opzoeken. Zeg bijvoorbeeld "markeer dit als gedaan", "snooze tot morgen om 9 uur" of "niet nodig" en hij voert het uit. Zeg meteen daarna "nee, niet dat" om het ongedaan te maken. Tijden volgen de tijdzone van je [Werkuren](work-hours.md).

The Machine luistert in de taal van de app en in de talen die je browser vermeldt. Op hoesten, lawaai en andere talen geeft hij geen antwoord. Die komen ook niet in het transcript.

Op de balk staan **Dempen** en **Beëindigen**. Neem afscheid en het gesprek eindigt vanzelf. Een gesprek duurt maximaal 10 minuten. In de laatste minuut zie je een aftelling. Begin opnieuw om verder te gaan.

## Praat al je to-do's door

Tik op **Praten** in de zijbalk, of in het menu op je telefoon. The Machine vertelt hoeveel to-do's er klaarstaan en neemt de to-do's onder **Voor jou** één voor één door, in de volgorde van je lijst. Hij laat weten wanneer een to-do met de status **Aan het voorbereiden…** klaar is.

Praten heeft een eigen pagina: de to-do waar je mee bezig bent staat bovenaan, met het concept en **Chat openen**.

Vraag om een concept voor te lezen of aan te passen, een to-do te snoozen, als gedaan te markeren of naar de volgende te gaan. Wat je over een to-do zegt, komt in de chat ervan. Als het even stil is, noemt The Machine nieuwe to-do's. Zeg "voeg een to-do toe om..." om er een toe te voegen zonder je plek kwijt te raken.

Bij het opruimen van spam of nieuwsbrieven noemt The Machine elke e-mail in een paar woorden en vraagt hij wat hij ermee moet doen. Antwoord zoals je tegen iemand zou antwoorden: "allemaal spam", "bewaar de tweede" of "overslaan". The Machine leest je keuzes voor en bewaart ze pas als je duidelijk ja zegt, bijvoorbeeld door **Keuzes bewaren** te zeggen. Tot die tijd verandert er niets.

Een stap die The Machine niet met spraak kan uitvoeren, zoals Behouden of Annuleren bij abonnementen, inloggen of een concept dat je moet kopiëren, noemt hij iets voor op het scherm. Daarna gaat hij verder. Als gedaan markeren en snoozen werken wel.

Vraag naar een persoon, organisatie, project, meeting of belofte. The Machine zoekt het op en laat het zien. Hij kan ook lezen wat er vlak voor en na een bericht kwam, of berichten op een rij zetten op basis van de afzender en het tijdstip. Hij kan ook to-do's afwijzen, hernoemen of opnieuw openen, ook to-do's onder **Gedaan / afgewezen**. Voor andere vragen geeft hij die door aan de chat van een nieuwe to-do en vertelt hij je het antwoord.

The Machine onthoudt eerdere gesprekken met jou. Vraag bijvoorbeeld "wat had ik ook alweer besloten over de offsite?" en hij vertelt het je, inclusief wanneer je dat zei. Dit werkt alleen via Praten in de zijbalk.

Ondertussen kun je andere pagina's bekijken: de balk blijft onderaan staan en met **Praten** ga je terug. Dit gesprek duurt maximaal 30 minuten. Op computers en Android gaat het op de achtergrond door. Op een iPhone stopt het zodra de app niet meer op het scherm staat.

## Op je horloge

Op een gekoppeld Wear OS-horloge start **Praten** op het hoofdscherm, de tegel **Praten** of de assistentknop die je lang ingedrukt houdt de volledige Praten-functie uit de zijbalk. The Machine doorloopt **Voor jou** één voor één en kan concepten verwerken, dingen opzoeken, eerdere gesprekken terughalen, iets uitvoeren met "doe het" en een bug melden met "een bug melden". Als je op het horloge een to-do opent, kun je ook **Praten** kiezen om alleen die to-do te bespreken.

Je horlogemicrofoon en -luidspreker worden gebruikt, of je verbonden Bluetooth-oordopjes als je die gebruikt. De livesessie loopt via de gekoppelde telefoonapp. Als de telefoon niet is verbonden, zegt het horloge **Telefoon niet verbonden** en start het gesprek niet.

Versturen werkt precies hetzelfde: concepten worden volledig voorgelezen, met elke Cc, Bcc, onderwerpregel, bijlage en tekst. Je moet duidelijk ja zeggen. **Ongedaan maken** telt af op het horlogescherm en via spraak. Concepten die te lang zijn, blijven klaarstaan op het scherm. Op het horloge zie je **Live**, de huidige to-do, **Dempen**, **Beëindigen** en de aftelling van de laatste minuut. Het gesprek gaat door als het scherm uit is en eindigt als je afscheid neemt. Bekijk [Wear OS-app voor je horloge](wear-os.md).

## Vraag iets en verstuur pas na je akkoord

Vraag iets, bijvoorbeeld "schrijf een antwoord waarin je zegt dat donderdag uitkomt", en The Machine geeft het door aan de chat van de to-do alsof je het zelf hebt getypt. De chat volgt de gebruikelijke regels.

De chat kan ook dingen opzoeken, zoals de openingstijden van een winkel. Je ziet dat The Machine ermee bezig is en kunt ondertussen blijven praten. Zodra het antwoord klaar is, vertelt The Machine je het en waar hij het heeft gevonden.

Zeg dat je een concept wilt versturen. The Machine leest het voor, inclusief de ontvanger, elke Cc en Bcc, het onderwerp, eventuele bijlagen en de tekst. Daarna vraagt hij bijvoorbeeld: "Dit antwoord per e-mail naar Sam versturen?". Je telefoon mag gewoon in je zak zitten. Zeg duidelijk ja, bijvoorbeeld "ja, versturen", en het concept wordt verstuurd.

- The Machine verstuurt precies het concept dat hij heeft voorgelezen. Als hij een persoon, Cc of Bcc, bijlage, bedrag, "niet" of de bestemming van een link heeft overgeslagen, wordt er niets verstuurd en vertelt hij wat hij heeft gemist. Als hij het twee keer mist, blijft het concept klaarstaan op het scherm. Verandert het concept, dan leest hij het opnieuw voor en vraagt hij opnieuw om je akkoord.
- Een concept dat te lang is om hardop voor te lezen, met meer dan 4.000 tekens of meer dan 20 personen, blijft klaarstaan op het scherm. Als je een vraag niet binnen 3 minuten beantwoordt, verloopt die.
- Zonder duidelijk ja wordt er niets verstuurd.
- Een concept dat je al hebt gezien of gehoord, wordt niet opnieuw voorgelezen. The Machine vraagt alleen bijvoorbeeld: "Naar Pat versturen?".
- Zeg "verstuur alle klaargezette concepten" en The Machine noemt iedereen in één vraag. Met één keer ja verstuurt hij ze allemaal.
- Na je akkoord toont Praten **Ongedaan maken** met een aftelling. Tik erop of zeg "ongedaan maken" of "wacht".
- Na het versturen zegt Praten "Verstuurd.". Bij de to-do zie je **Verstuurd naar** die persoon, met het tijdstip. Als het niet is gelukt, vertelt Praten waarom. Vraag op elk moment "is het verstuurd?". The Machine controleert het en gokt nooit.

Je kunt ook op **Goedkeuren** tikken.

Zeg "doe het" om The Machine aan de slag te laten gaan met de to-do, net als met **Doe het**. Zeg "een bug melden" om een bugrapport te versturen, net als met **Een bug melden** in Help.

## Een stem kiezen

Kies in **Instellingen**, onder **Algemeen** en **Spraakinvoer**, een **Stem**. Tik op afspelen om de stem te horen. **Cedar** is de standaardstem. De Cove-stem van ChatGPT is niet beschikbaar.

## Een verslag in de chat

Alles wat je zegt, komt onder een regel met **Live gepraat** in de chat van de to-do te staan, zodat je het later kunt teruglezen.

## Wat je nodig hebt

Live praten gebruikt de stem van OpenAI. Je Machine heeft daarom een van deze dingen nodig:

- Een login bij ChatGPT: inbegrepen bij abonnementen die dit aanbieden.
- Een OpenAI API-sleutel: OpenAI rekent per minuut af. Dat staat op de balk. Als je beide hebt, gebruikt je Machine de sleutel.

Bij **Instellingen**, **Algemeen** en **Spraakinvoer** zie je of Live praten klaar is. Zonder OpenAI verschijnt de golf niet. Je audio gaat rechtstreeks vanuit je browser naar OpenAI.

## Als het niet werkt

- **De microfoon is geblokkeerd**: geef deze site toegang tot de microfoon via de browserinstellingen.
- **De microfoon is uitgeschakeld voor The Machine**: zet hem in de desktopapp aan via de instellingen van je computer. Op een Mac: Systeeminstellingen, Privacy en beveiliging, Microfoon.
- **De microfoon kon niet worden gestart**: misschien gebruikt een andere app de microfoon. Sluit die app en probeer het opnieuw.
- **Live praten kon niet worden gestart**: controleer je login bij ChatGPT of je OpenAI-sleutel en probeer het opnieuw.
- **Praten duurde te lang om te starten** of de AI op je Machine **antwoordt niet**: probeer het over een minuut opnieuw.
- **De verbinding met Live praten is verbroken**: start opnieuw. Wat je hebt gezegd, blijft in de chat staan.
- The Machine zegt dat hij je niet kan verstaan: controleer je microfoon of typ in de chat.
