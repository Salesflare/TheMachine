---
title: Live praten
area: cards
summary: Een gesproken gesprek met The Machine over een to-do, met de stem van OpenAI. Dit werkt in de chat van de to-do. Een concept wordt pas verstuurd nadat je ermee hebt ingestemd.
covers: talk-live
code: talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 73673ff2f439578c
---
## Een gesprek starten

Tik in de chat van een to-do op de golf naast de microfoon en geef toegang tot de microfoon als daarom wordt gevraagd. Praat zodra de balk **Live** aangeeft, net als tijdens een telefoongesprek. The Machine antwoordt hardop. Praat eroverheen om hem te onderbreken.

Hij kent deze to-do: de berichten, het concept en de chat. Hij kan ook je andere to-do's opzoeken. Zeg "markeer dit als gedaan", "snooze dit tot morgen om 9 uur" of "niet nodig", en hij doet het. Zeg meteen daarna "nee, niet dat" om het ongedaan te maken. Tijden volgen de tijdzone van je [Werkuren](work-hours.md).

Hij luistert in de taal van de app en in de talen die je browser vermeldt. Op hoesten, lawaai en andere talen reageert hij niet. Die komen ook niet in het transcript.

De balk bevat **Dempen** en **Beëindigen**. Zeg gedag en het gesprek wordt automatisch beëindigd. Een gesprek duurt maximaal 10 minuten. In de laatste minuut zie je een aftelling. Start opnieuw om verder te gaan.

## Praten over al je to-do's

Tik op **Praten** in de zijbalk, of in het menu op een telefoon. The Machine vertelt hoeveel to-do's er zijn en behandelt de to-do's onder **Voor jou** één voor één, in de volgorde van je lijst. Hij laat het weten wanneer een to-do met de status **Aan het voorbereiden…** klaar is.

Praten heeft een eigen pagina. De to-do waar hij mee bezig is staat bovenaan, met het concept en **Chat openen**.

Vraag hem een concept voor te lezen, aan te passen, te snoozen, als gedaan te markeren of naar de volgende to-do te gaan. Wat je over een to-do zegt, komt in de chat ervan. Hij noemt nieuwe to-do's tijdens een pauze. Zeg "voeg een to-do toe om..." om er een toe te voegen zonder je plek kwijt te raken.

Bij het opruimen van spam of nieuwsbrieven noemt hij elke e-mail in een paar woorden en vraagt hij wat ermee moet gebeuren. Antwoord zoals je tegen iemand zou doen: "alles is spam", "bewaar de tweede" of "overslaan" om die te laten staan. Hij herhaalt je keuzes en bewaart ze pas nadat je duidelijk ja hebt gezegd, bijvoorbeeld met **Keuzes bewaren**. Tot dat moment verandert er niets.

Een stap die hij niet met je stem kan uitvoeren, zoals Behouden of Annuleren bij abonnementen, inloggen of een concept dat je moet kopiëren, zegt hij dat je op het scherm moet doen. Daarna gaat hij verder. Markeren als gedaan en snoozen kan wel.

Vraag naar een persoon, organisatie, project, meeting of belofte. Hij zoekt het op en laat het zien. Hij kan voorlezen wat er vlak vóór en na een bericht is gekomen, of berichten opsommen op afzender en tijdstip. Hij kan ook to-do's afwijzen, hernoemen of opnieuw openen, ook to-do's onder **Gedaan / afgewezen**. Voor andere vragen geeft hij de vraag door aan de chat van een nieuwe to-do en vertelt hij je het antwoord.

Hij onthoudt eerdere gesprekken met je. Vraag "wat had ik besloten over de offsite?" en hij vertelt het je, inclusief wanneer je dat zei. Alleen Praten in de zijbalk kan dit.

Je kunt ondertussen andere pagina's openen. De balk blijft onderaan staan en met **Praten** ga je terug. Dit gesprek duurt maximaal 30 minuten. Op computers en Android gaat het op de achtergrond verder. Op iPhone stopt het zodra de app niet meer in beeld is.

## Op je horloge

Op een gekoppeld Wear OS-horloge start **Praten** op het hoofdscherm, de tegel **Praten** of de assistentknop die je ingedrukt houdt op je horloge (na de [directe antwoorden](wear-os.md#instant-answers)) de volledige Praten-functie van de zijbalk. Hij behandelt de to-do's onder **Voor jou** één voor één, verwerkt concepten en zoekopdrachten, onthoudt eerdere gesprekken en voert "doe het" en "meld een bug" uit. Als je een to-do op het horloge opent, kun je ook **Praten** kiezen om alleen die to-do te bespreken.

De audio gebruikt de microfoon en luidspreker van het horloge, of aangesloten Bluetooth-oordopjes als die er zijn. De livesessie draait in de gekoppelde telefoonapp. Als de telefoon geen verbinding heeft, meldt het horloge **Telefoon niet verbonden** en start de sessie niet.

Praten op het horloge telt niet als een concept op het scherm bekijken. Open een concept op je telefoon of computer om het zelf te lezen.

Versturen werkt precies hetzelfde: concepten worden volledig voorgelezen, met elke Cc, Bcc, elk onderwerp, bestand en elke tekst. Je moet duidelijk ja zeggen. **Ongedaan maken** telt af op het scherm van het horloge en via je stem. Concepten die te lang zijn, moeten op het scherm worden afgehandeld. Op het horloge zie je **Live**, de huidige to-do, **Dempen**, **Beëindigen** en de aftelling van de laatste minuut. De sessie gaat door als het scherm uit is en wordt beëindigd als je gedag zegt. Bekijk de [Wear OS-app voor je horloge](wear-os.md).

## Vragen stellen en versturen na bevestiging

Vraag om iets te doen, bijvoorbeeld "schrijf een antwoord waarin je zegt dat donderdag uitkomt". The Machine geeft dit door aan de chat van de to-do, alsof je het zelf hebt getypt. De chat volgt de gebruikelijke regels.

De chat kan ook dingen opzoeken, zoals de openingstijden van een winkel. Je ziet dat hij bezig is en kunt blijven praten. Als het antwoord klaar is, vertelt The Machine je het antwoord en waar hij het heeft gevonden.

Zeg dat je een concept wilt versturen. The Machine leest het voor, met de ontvangers, elke Cc en Bcc, het onderwerp, eventuele bestanden en de tekst, en vraagt bijvoorbeeld: "Deze reactie per e-mail naar Sam versturen?" Je kunt je telefoon in je zak laten. Zeg duidelijk ja, bijvoorbeeld "ja, verstuur maar", en het concept wordt verstuurd.

- Hij verstuurt precies het concept dat hij heeft voorgelezen. Als hij een persoon, Cc of Bcc, bestand, bedrag, "niet" of de bestemming van een link heeft overgeslagen, wordt er niets verstuurd en vertelt hij wat hij heeft gemist. Als hij twee keer iets mist, moet je het concept op het scherm afhandelen. Als het concept verandert, leest hij het opnieuw voor en vraagt hij opnieuw om bevestiging.
- Een concept dat te lang is om hardop voor te lezen, met meer dan 4,000 tekens of meer dan 20 personen, moet je op het scherm afhandelen. Als je niet binnen 3 minuten antwoordt, verloopt de vraag.
- Zonder een duidelijk ja wordt er niets verstuurd.
- Een concept dat je al hebt gezien of gehoord, wordt niet opnieuw voorgelezen. Hij vraagt alleen bijvoorbeeld: "Naar Pat versturen?".
- Zeg "verstuur alle klaargezette concepten" en hij noemt iedereen in één vraag. Met één keer ja worden ze allemaal verstuurd.
- Na je bevestiging toont Praten **Ongedaan maken** met een aftelling. Tik erop of zeg "ongedaan maken" of "wacht".
- Na het versturen zegt Praten "Verstuurd." en toont de to-do **Verstuurd naar** die persoon, met het tijdstip. Als het niet is gelukt, vertelt Praten waarom. Vraag "is het verstuurd?" wanneer je wilt. Hij controleert het en raadt nooit.

Je kunt ook op **Goedkeuren** tikken.

Zeg "doe het" om The Machine de to-do te laten uitvoeren, net als met **Doe het**. Zeg "meld een bug" om een bugrapport te versturen, net als met **Een bug melden** in Hulp.

## Een stem kiezen

Kies in **Instellingen**, onder **Algemeen** en **Spraakinvoer**, een **Stem** en tik op afspelen om die te horen. **Cedar** is de standaardstem. De stem Cove van ChatGPT is niet beschikbaar.

## Een verslag in de chat

Alles wat wordt gezegd, komt onder een regel **Live gepraat** in de chat van de to-do te staan. Zo kun je het later teruglezen.

**Oefenen met je stem** bij een meetingbriefing, een vroege preview die standaard is uitgeschakeld, is de uitzondering. Je oefent met een gesimuleerde gesprekspartner. Er wordt niets bewaard en er kan niets worden opgezocht of verstuurd ([Agenda](calendar.md)).

## Wat je nodig hebt

Live praten gebruikt de stem van OpenAI. Je Machine heeft daarom een van deze opties nodig:

- Inloggen met ChatGPT: inbegrepen bij abonnementen waarbij dit beschikbaar is.
- Een API-sleutel van OpenAI: OpenAI rekent per minuut en de balk geeft dit aan. Als je beide hebt, gebruikt je Machine de sleutel.

Onder **Instellingen**, **Algemeen** en **Spraakinvoer** zie je of Live praten klaar is. Zonder OpenAI wordt de golf niet getoond. Je audio gaat rechtstreeks vanuit je browser naar OpenAI.

## Als het niet werkt

- **De microfoon is geblokkeerd**: geef deze site toegang tot de microfoon in de instellingen van je browser.
- **De microfoon is uitgeschakeld voor The Machine**: schakel hem in de desktopapp in via de instellingen van je computer. Op een Mac: Systeeminstellingen, Privacy en beveiliging, Microfoon.
- **De microfoon kon niet worden gestart**: een andere app gebruikt hem mogelijk. Sluit die app en probeer het opnieuw.
- **Live praten kon niet worden gestart**: controleer je ChatGPT-login of OpenAI-sleutel en probeer het opnieuw.
- **Het starten van Praten duurde te lang** of de AI op je Machine **antwoordt niet**: probeer het over een minuut opnieuw.
- **De verbinding met Live praten is verbroken**: start opnieuw. Wat er is gezegd, blijft in de chat staan.
- Hij zegt dat hij je woorden niet kan verstaan: controleer je microfoon of typ in de chat.
