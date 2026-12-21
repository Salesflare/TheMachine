---
title: Live praten
area: cards
summary: Een gesproken gesprek met The Machine over een to-do, met de stem van OpenAI. Dit werkt in de chat van de to-do. Een concept wordt pas verstuurd nadat je daarvoor toestemming geeft.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: b71a90ec653e27e0
---
## Een gesprek starten

Tik in de chat van een to-do op de golf naast de microfoon en geef zo nodig toestemming voor de microfoon. Als de balk **Live** aangeeft, kun je praten alsof je aan het bellen bent. The Machine antwoordt hardop. Praat erdoorheen om hem te onderbreken.

Hij kent deze to-do: de berichten, het concept en de chat. Ook kan hij je andere to-do's opzoeken. Zeg bijvoorbeeld "markeer dit als gedaan", "snooze tot morgen om 9 uur" of "niet nodig" en hij doet het. Zeg meteen daarna "nee, niet dat" om het ongedaan te maken. Tijden volgen de tijdzone van je [Werkuren](work-hours.md).

Hij luistert in de taal van de app en in de talen die je browser vermeldt. Op hoesten, lawaai en andere talen reageert hij niet. Die komen ook niet in het transcript.

De balk bevat **Dempen** en **Beëindigen**. Zeg gedag en het gesprek wordt vanzelf beëindigd. Een gesprek duurt maximaal 10 minuten. Tijdens de laatste minuut zie je een aftelling. Start opnieuw om verder te gaan.

## Praten over al je to-do's

Tik op **Praten** in de zijbalk, of in het menu op je telefoon. The Machine vertelt hoeveel to-do's er zijn en behandelt de to-do's onder **Voor jou** één voor één, in de volgorde van je lijst. Hij laat weten wanneer een to-do met de status **Aan het voorbereiden…** klaar is.

Praten heeft een eigen pagina. De to-do waar hij mee bezig is, staat bovenaan, met het concept en **Chat openen**.

Vraag hem een concept voor te lezen, aan te passen, te snoozen, als gedaan te markeren of naar de volgende to-do te gaan. Wat je over een to-do zegt, komt in de chat ervan. Tijdens een pauze noemt hij nieuwe to-do's. Zeg "voeg een to-do toe voor..." om er een toe te voegen zonder je plek te verliezen.

Bij het opruimen van spam of nieuwsbrieven noemt hij elke e-mail in een paar woorden en vraagt hij wat hij ermee moet doen. Antwoord zoals je tegen iemand zou doen: "alles is spam", "bewaar de tweede" of "overslaan" om die te laten staan. Hij leest je keuzes voor en bewaart ze pas nadat je duidelijk ja hebt gezegd, bijvoorbeeld met **Keuzes bewaren**. Daarvoor verandert er niets.

Een stap die hij niet met je stem kan uitvoeren, zoals Behouden of Annuleren bij abonnementen, inloggen of een concept dat je moet kopiëren, laat hij weten dat je daarvoor het scherm nodig hebt. Daarna gaat hij verder. Als gedaan markeren en snoozen werken wel.

Vraag naar een persoon, organisatie, project, meeting of belofte en hij zoekt die op en laat die zien. Hij kan lezen wat vlak voor en na een bericht kwam, of berichten op een rij zetten op basis van wie ze heeft verstuurd en wanneer. Ook kan hij to-do's afwijzen, hernoemen of opnieuw openen, ook to-do's onder **Gedaan / afgewezen**. Voor andere vragen geeft hij de vraag door aan de chat van een nieuwe to-do en vertelt hij je het antwoord.

Hij onthoudt wat jullie eerder hebben besproken. Vraag bijvoorbeeld "wat had ik besloten over de offsite?" en hij vertelt het je, met wanneer je dat zei. Alleen Praten in de zijbalk kan dit.

Ondertussen kun je andere pagina's bekijken. De balk blijft onderaan staan en **Praten** brengt je terug. Dit gesprek duurt maximaal 30 minuten. Op computers en Android gaat het op de achtergrond verder. Op iPhone stopt het zodra de app niet meer op het scherm staat.

## Op je horloge

Op een gekoppeld Wear OS-horloge start je met **Praten** op het hoofdscherm, de tegel **Praten** of de assistentknop die je lang indrukt op het horloge (na de [directe antwoorden](wear-os.md#instant-answers)) de volledige Praten-functie uit de zijbalk. Die behandelt **Voor jou** één voor één, concepten, zoekopdrachten, eerdere gesprekken, "doe het" en "meld een bug". Als je op het horloge een to-do opent, kun je ook **Praten** kiezen om alleen die to-do te bespreken.

Het geluid gebruikt de microfoon en luidspreker van het horloge, of verbonden Bluetooth-oortjes als die beschikbaar zijn. De livesessie draait in de app op de gekoppelde telefoon. Als de telefoon niet is verbonden, zegt het horloge **Telefoon niet verbonden** en start het gesprek niet.

Praten op het horloge geldt niet als een concept op het scherm bekijken. Wil je zelf een concept lezen, open het dan op je telefoon of computer.

Voor versturen gelden precies dezelfde regels: concepten worden volledig voorgelezen, inclusief elke Cc, Bcc, het onderwerp, bestanden en tekst. Je moet duidelijk ja zeggen. De aftelling voor **Ongedaan maken** staat op het horlogescherm en is ook met je stem te bedienen. Concepten die te lang zijn, wachten tot je het scherm gebruikt. Op het horloge zie je **Live**, de huidige to-do, **Dempen**, **Beëindigen** en de aftelling van de laatste minuut. Het gesprek gaat door als het scherm uit staat en wordt beëindigd als je gedag zegt. Bekijk de [Wear OS-app voor je horloge](wear-os.md).

## Vraag iets en verstuur na je toestemming

Vraag bijvoorbeeld "schrijf een antwoord waarin je zegt dat donderdag goed uitkomt". The Machine geeft je verzoek door aan de chat van de to-do, alsof je het zelf had getypt. De chat volgt de gebruikelijke regels.

De chat kan ook dingen opzoeken, zoals de openingstijden van een winkel. Je ziet dat hij bezig is en kunt ondertussen blijven praten. Als het antwoord klaar is, vertelt The Machine je het antwoord en waar hij het heeft gevonden.

Zeg dat je een concept wilt versturen. The Machine leest het voor (aan wie het gericht is, met elke Cc en Bcc, het onderwerp, eventuele bestanden en de tekst) en vraagt bijvoorbeeld: "Dit antwoord per e-mail naar Sam versturen?". Je kunt je telefoon in je zak laten. Zeg duidelijk ja, bijvoorbeeld "ja, verstuur het", en het concept wordt verstuurd.

- Hij verstuurt precies het concept dat hij heeft voorgelezen. Als hij een persoon, Cc of Bcc, bestand, bedrag, "niet" of de bestemming van een link heeft overgeslagen, wordt er niets verstuurd en vertelt hij wat hij heeft gemist. Als hij twee keer iets mist, blijft het concept op het scherm staan. Verandert het concept, dan leest hij het opnieuw voor en vraagt hij opnieuw om toestemming.
- Een concept dat te lang is om hardop voor te lezen (meer dan 4.000 tekens of meer dan 20 personen), blijft op het scherm staan. Een vraag waarop je niet binnen 3 minuten antwoordt, verloopt.
- Zonder duidelijk ja wordt er niets verstuurd.
- Een concept dat je al hebt gezien of gehoord, wordt niet opnieuw voorgelezen. Hij vraagt alleen bijvoorbeeld: "Naar Pat versturen?".
- Zeg "verstuur alle klaargezette concepten" en hij noemt iedereen in één vraag. Met één keer ja worden ze allemaal verstuurd.
- Na je toestemming toont Praten **Ongedaan maken** met een aftelling. Tik erop of zeg "ongedaan maken" of "wacht".
- Na het versturen zegt Praten "Verstuurd." en toont de to-do **Verstuurd naar** die persoon en het tijdstip. Als het niet is gelukt, vertelt Praten waarom. Vraag op elk moment "is het verstuurd?". Hij controleert het en raadt nooit.

Tik op **Goedkeuren** werkt ook.

Zeg "doe het" om The Machine met de to-do aan de slag te laten gaan, net als met **Doe het**. Zeg "meld een bug" om een bugrapport te versturen, net als met **Een bug melden** in Help.

## Een stem kiezen

Kies in **Instellingen**, onder **Algemeen** en **Spraakinvoer**, een **Stem** en tik op afspelen om die te horen. **Cedar** is de standaardstem. De Cove-stem van ChatGPT is niet beschikbaar.

## Een verslag in de chat

Alles wat je zegt, komt onder de regel **Live gepraat** in de chat van de to-do te staan, zodat je het later kunt teruglezen.

**Oefenen met je stem** bij een meetingbriefing (een vroege preview die standaard uitstaat) is de uitzondering. Je oefent met een gesimuleerde andere partij. Er wordt niets bewaard en er kan niets worden opgezocht of verstuurd ([Agenda](calendar.md)).

## Wat je nodig hebt

Voor live praten gebruikt The Machine de stem van OpenAI. Je Machine heeft daarom een van deze twee dingen nodig:

- Een ChatGPT-login: inbegrepen bij abonnementen die dit aanbieden.
- Een OpenAI API-sleutel: OpenAI rekent kosten per minuut. Dat staat op de balk. Als je beide hebt, gebruikt je Machine de sleutel.

Onder **Instellingen**, **Algemeen** en **Spraakinvoer** zie je of live praten klaar is. Zonder OpenAI wordt de golf niet weergegeven. Je audio gaat vanuit je browser rechtstreeks naar OpenAI.

## Als het niet werkt

- **De microfoon is geblokkeerd**: geef deze site toestemming voor de microfoon in de instellingen van je browser.
- **De microfoon staat uit voor The Machine**: schakel de microfoon in de desktopapp in via de instellingen van je computer. Op een Mac: Systeeminstellingen, Privacy en beveiliging, Microfoon.
- **De microfoon kon niet worden gestart**: een andere app gebruikt hem mogelijk. Sluit die app en probeer het opnieuw.
- **Live praten kon niet worden gestart**: controleer je ChatGPT-login of OpenAI-sleutel en probeer het opnieuw.
- **Het duurde te lang om Praten te starten** of de **AI op je Machine antwoordt niet**: probeer het over een minuut opnieuw.
- **Live praten heeft de verbinding verloren**: start opnieuw. Wat je hebt gezegd, blijft in de chat staan.
- Hij zegt dat hij je niet kan verstaan: controleer je microfoon of typ in de chat.
