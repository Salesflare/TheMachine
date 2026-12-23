---
title: Live praten
area: cards
summary: Een gesproken gesprek met The Machine over een to-do, met de stem van OpenAI. Het werkt in de chat van een to-do en verstuurt een concept pas nadat je daarvoor toestemming geeft.
covers: talk-live
code: talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 78ab1884e9dba467
---
## Een gesprek starten

Tik in de chat van een to-do op de golf naast de microfoon en geef toegang tot de microfoon als daarom wordt gevraagd. Praat zodra de balk **Live** aangeeft, net als tijdens een telefoongesprek. The Machine antwoordt hardop. Praat erdoorheen om te onderbreken.

The Machine kent deze to-do: de berichten, het concept en de chat. Ook kan hij je andere to-do's opzoeken. Zeg bijvoorbeeld "markeer dit als gedaan", "snooze dit tot morgen om 9 uur" of "niet nodig" en hij voert het uit. Zeg meteen daarna "nee, niet die" om het ongedaan te maken. Tijden volgen de tijdzone van je [Werkuren](work-hours.md).

The Machine luistert in de taal van de app en in de talen die je browser vermeldt. Op hoesten, geluiden en andere talen volgt geen antwoord en ze komen niet in het transcript.

In de balk staan **Dempen** en **Beëindigen**. Zeg gedag en het gesprek eindigt vanzelf. Een gesprek duurt maximaal 10 minuten. In de laatste minuut zie je een aftelling. Start opnieuw om verder te gaan.

## Praten over al je to-do's

Tik op **Praten** in de zijbalk, of in het menu op je telefoon. The Machine vertelt hoeveel to-do's er klaarstaan en behandelt de to-do's onder **Voor jou** één voor één, in de volgorde van je lijst. Hij vertelt het wanneer een to-do met de status **Aan het voorbereiden…** klaar is.

Praten heeft een eigen pagina: de to-do waar je mee bezig bent staat bovenaan, met het concept en **Chat openen**.

Vraag The Machine om een concept voor te lezen, aan te passen, te snoozen, als gedaan te markeren of om naar de volgende to-do te gaan. Wat je over een to-do zegt, komt in de chat ervan. Tijdens een pauze vertelt hij over nieuwe to-do's. Zeg "voeg een to-do toe om..." om er een toe te voegen zonder je plek kwijt te raken.

Bij het opruimen van spam of nieuwsbrieven noemt hij elke e-mail in een paar woorden en vraagt hij wat hij ermee moet doen. Antwoord zoals je tegen iemand zou praten: "allemaal spam", "bewaar de tweede" of "overslaan" om de e-mail te laten staan. Hij herhaalt je keuzes en slaat ze pas op nadat je duidelijk akkoord bent gegaan, bijvoorbeeld met **Keuzes bewaren**. Daarvoor verandert er niets.

Een stap die hij niet met je stem kan uitvoeren, zoals Behouden of Annuleren bij abonnementen, inloggen of een concept dat je moet kopiëren, laat hij weten dat je daarvoor het scherm nodig hebt. Daarna gaat hij verder. Als gedaan markeren en snoozen kan wel.

Vraag naar een persoon, organisatie, project, meeting of belofte. The Machine zoekt het op en laat het zien. Hij kan voorlezen wat er vlak voor en na een bericht is verstuurd, of berichten op een rij zetten op basis van afzender en tijdstip. Ook kan hij to-do's afwijzen, hernoemen of opnieuw openen, waaronder to-do's onder **Gedaan / afgewezen**. Voor andere vragen zet hij die door naar de chat van een nieuwe to-do en vertelt hij je het antwoord.

The Machine onthoudt eerdere gesprekken met je. Vraag bijvoorbeeld "wat had ik besloten over de offsite?" en hij vertelt het je, inclusief wanneer je dat zei. Alleen Praten in de zijbalk kan dit.

Je kunt ondertussen andere pagina's openen: de balk blijft onderaan staan en met **Praten** ga je terug. Dit gesprek duurt maximaal 30 minuten. Op computers en Android gaat het op de achtergrond verder. Op iPhone stopt het zodra de app niet meer op het scherm staat.

Als je de pagina opnieuw laadt of sluit, eindigt Praten. Staat het nog open op een ander apparaat, kies dan **Daar stoppen en hier starten**.

## Op je horloge

Op een gekoppeld Wear OS-horloge start je met **Praten** op het hoofdscherm, de tegel **Praten** of de assistentknop die je ingedrukt houdt op het horloge (na de [directe antwoorden](wear-os.md#instant-answers)) de volledige Praten-ervaring uit de zijbalk. The Machine behandelt de to-do's onder **Voor jou** één voor één, verwerkt concepten en zoekopdrachten, onthoudt eerdere gesprekken en voert "doe het" en "meld een bug" uit. Als je een to-do op het horloge opent, kun je ook **Praten** kiezen om alleen die to-do te bespreken.

De audio loopt via de microfoon en luidspreker van het horloge, of via een verbonden Bluetooth-oortje als dat beschikbaar is. De live-sessie loopt in de app op de gekoppelde telefoon. Als de telefoon niet is verbonden, zegt het horloge **Telefoon niet verbonden** en start de sessie niet.

Praten op het horloge telt niet als een concept op het scherm bekijken. Wil je er zelf een lezen, open het dan op je telefoon of computer.

Voor versturen gelden precies dezelfde regels: concepten worden volledig voorgelezen, inclusief alle Cc's, Bcc's, het onderwerp, bestanden en tekst. Je moet duidelijk akkoord gaan. **Ongedaan maken** telt af op het horlogescherm en via spraak. Concepten die te lang zijn, wachten tot je het scherm gebruikt. Op het horloge zie je **Live**, de huidige to-do, **Dempen**, **Beëindigen** en de aftelling van de laatste minuut. Praten gaat door als het scherm uitstaat en eindigt wanneer je gedag zegt. Bekijk de [Wear OS-app voor je horloge](wear-os.md).

## Vraag iets en verstuur met toestemming

Vraag bijvoorbeeld "schrijf een antwoord waarin je zegt dat donderdag goed uitkomt". The Machine geeft dit door aan de chat van de to-do alsof je het daar zelf hebt getypt. De chat volgt de gebruikelijke regels.

De chat kan ook dingen opzoeken, zoals de openingstijden van een winkel. Je ziet dat The Machine bezig is en kunt ondertussen blijven praten. Zodra het antwoord klaar is, vertelt The Machine het je en laat hij zien waar hij het heeft gevonden.

Zeg dat je een concept wilt versturen. The Machine leest het voor, inclusief de ontvangers, alle Cc's en Bcc's, het onderwerp, eventuele bestanden en de tekst. Daarna vraagt hij bijvoorbeeld: "Deze reactie per e-mail naar Sam versturen?" Je kunt je telefoon in je zak houden. Zeg duidelijk ja, bijvoorbeeld "ja, verstuur maar", en het concept wordt verstuurd.

- The Machine verstuurt precies het concept dat hij heeft voorgelezen. Als hij een persoon, Cc of Bcc, bestand, bedrag, "niet" of de bestemming van een link heeft weggelaten, wordt er niets verstuurd en vertelt hij wat hij heeft gemist. Als hij het twee keer mist, staat het concept voor je klaar op het scherm. Als het concept verandert, leest hij het opnieuw voor en vraagt hij opnieuw om toestemming.
- Een concept dat te lang is om hardop voor te lezen, meer dan 4.000 tekens of meer dan 20 personen, wacht op het scherm. Als je niet binnen 3 minuten antwoordt, vervalt de vraag.
- Zonder een duidelijk ja wordt er niets verstuurd.
- Een concept dat je al hebt gezien of gehoord, wordt niet opnieuw voorgelezen. The Machine vraagt alleen bijvoorbeeld: "Versturen naar Pat?".
- Dit werkt ook voor andere stappen van een to-do, zoals afspraken toevoegen, mensen uitnodigen en een formulier versturen. Praten vertelt wat er gaat gebeuren. Met één keer ja kun je toestemming geven voor meerdere stappen.
- Vraag "wat heb ik verstuurd?" en The Machine leest het verzonden bericht voor.
- Voor sommige dingen heb je nog steeds het scherm nodig, zoals inloggen of iets overdragen aan een teamgenoot. Praten vertelt dat eerst en de knop staat op de kaart.
- Zeg "verstuur alle klaargezette items" en The Machine noemt iedereen in één vraag. Met één keer ja verstuurt hij ze allemaal.
- Na je toestemming toont Praten **Ongedaan maken** met een aftelling. Tik erop of zeg "ongedaan maken" of "wacht".
- Na het versturen zegt Praten "Verstuurd." De to-do toont **Verstuurd naar** die persoon en het tijdstip. Als het versturen is mislukt, vertelt Praten waarom. Vraag op elk moment "is het verstuurd?". The Machine controleert het en raadt nooit.

Je kunt ook op **Goedkeuren** tikken.

Zeg "doe het" om The Machine aan de slag te laten gaan met de to-do, net als met **Doe het**. Zeg "meld een bug" om een bugrapport te versturen, net als met **Een bug melden** in Help.

## Een stem kiezen

Kies in **Instellingen**, **Algemeen**, onder **Spraakinvoer** een **Stem** en tik op afspelen om die te horen. **Cedar** is de standaardstem. De Cove-stem van ChatGPT is niet beschikbaar.

## Een verslag in de chat

Alles wat wordt gezegd, komt onder de regel **Live gepraat** in de chat van de to-do te staan, zodat je het later kunt teruglezen.

**Oefenen met je stem** bij een meetingbriefing, een vroege preview die standaard uitstaat, is een uitzondering. Je oefent met een gesimuleerde gesprekspartner. Er wordt niets bewaard en er kan niets worden opgezocht of verstuurd ([Agenda](calendar.md)).

## Wat je nodig hebt

Live praten gebruikt de stem van OpenAI. Je Machine heeft dus een van deze dingen nodig:

- Een login voor ChatGPT: inbegrepen bij abonnementen die dit aanbieden.
- Een OpenAI API-sleutel: OpenAI rekent per minuut en de balk vermeldt dat. Als je beide hebt, gebruikt je Machine de sleutel.

Onder **Instellingen**, **Algemeen**, **Spraakinvoer** zie je of Live praten klaar is. Zonder OpenAI wordt de golf niet weergegeven. Je audio gaat rechtstreeks vanuit je browser naar OpenAI.

## Als het niet werkt

- **De microfoon is geblokkeerd**: geef deze site toegang tot de microfoon via de instellingen van je browser.
- **De microfoon staat uit voor The Machine**: zet de microfoon in de desktopapp aan via de instellingen van je computer. Op een Mac: Systeeminstellingen, Privacy en beveiliging, Microfoon.
- **De microfoon kan niet worden gestart**: misschien gebruikt een andere app de microfoon. Sluit die app en probeer het opnieuw.
- **Praten kan niet worden gestart**: controleer je ChatGPT-login of OpenAI-sleutel en probeer het opnieuw.
- **Het starten van Praten duurt te lang** of de AI op je Machine **antwoordt niet**: probeer het over een minuut opnieuw.
- **Praten heeft de verbinding verloren**: start opnieuw. Wat er is gezegd, blijft in de chat staan.
- The Machine zegt dat hij je niet kan verstaan: controleer je microfoon of typ in de chat.
