---
title: Live praten
area: cards
summary: Een gesproken gesprek met The Machine over een to-do, met de stem van OpenAI. Dit werkt in de chat van de to-do. Een concept wordt pas verstuurd nadat je ermee akkoord bent gegaan.
covers: talk-live
code: talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: bd93e33210c14fbd
---
## Een gesprek starten

Tik in de chat van een to-do op de golf naast de microfoon en geef toegang tot de microfoon als daarom wordt gevraagd. Praat zodra de balk **Live** aangeeft, net als tijdens een telefoongesprek. The Machine antwoordt hardop. Praat erdoorheen om te onderbreken.

The Machine kent deze to-do: de berichten, het concept en de chat. Ook kan hij je andere to-do's opzoeken. Zeg 'markeer dit als gedaan', 'snooze tot morgen om 9 uur' of 'niet nodig' en hij voert het uit. Zeg direct daarna 'nee, niet dat' om het ongedaan te maken. Tijden volgen de tijdzone van je [Werkuren](work-hours.md).

The Machine luistert in de taal van de app en in de talen die je browser vermeldt. Op hoesten, geluiden en andere talen antwoordt hij niet. Die komen ook niet in het transcript.

De balk bevat **Dempen** en **Beëindigen**. Zeg gedag en het gesprek eindigt vanzelf. Een gesprek duurt maximaal 10 minuten. In de laatste minuut wordt afgeteld. Start opnieuw om verder te praten.

## Praten over al je to-do's

Tik op **Praten** in de zijbalk, of in het menu op je telefoon. The Machine vertelt hoeveel to-do's er zijn en behandelt de to-do's onder **Voor jou** één voor één, in de volgorde van je lijst. Hij vertelt je wanneer een to-do met de status **Aan het voorbereiden…** klaar is.

Praten heeft een eigen pagina: de to-do waar je mee bezig bent staat bovenaan, met het concept en **Chat openen**.

Vraag The Machine om een concept voor te lezen, te wijzigen, te snoozen, als gedaan te markeren of naar de volgende to-do te gaan. Wat je over een to-do zegt, komt in de chat ervan terecht. Bij een pauze noemt hij nieuwe to-do's. Zeg 'voeg een to-do toe om...' om er een toe te voegen zonder je plek te verliezen.

Bij het opruimen van spam of nieuwsbrieven noemt hij elke e-mail in een paar woorden en vraagt hij wat hij ermee moet doen. Antwoord zoals je tegen iemand zou praten: 'allemaal spam', 'bewaar de tweede' of 'sla over' om hem te laten staan. The Machine herhaalt je keuzes en slaat ze pas op nadat je duidelijk akkoord bent gegaan, bijvoorbeeld met **Keuzes bewaren**. Daarvoor verandert er niets.

Een stap die hij niet met je stem kan uitvoeren, zoals Behouden of Annuleren bij abonnementen, een login of een concept dat je moet kopiëren, noemt hij iets waarvoor je het scherm nodig hebt. Daarna gaat hij verder. Als gedaan markeren en snoozen kan wel.

Vraag naar een persoon, organisatie, project, meeting of belofte. The Machine zoekt het op en laat het zien. Hij kan lezen wat er vlak voor en na een bericht kwam, of berichten opsommen op afzender en tijdstip. Ook kan hij to-do's afwijzen, hernoemen of heropenen, ook to-do's onder **Gedaan / afgewezen**. Voor al het andere geeft hij de vraag door aan de chat van een nieuwe to-do en vertelt hij je het antwoord.

The Machine onthoudt eerdere gesprekken met je. Vraag 'wat had ik besloten over de offsite?' en hij vertelt het je, inclusief wanneer je dat zei. Alleen Praten in de zijbalk kan dit.

Ondertussen kun je andere pagina's bekijken: de balk blijft onderaan staan en **Praten** brengt je terug. Dit gesprek duurt maximaal 30 minuten. Op computers en Android gaat het op de achtergrond door. Op een iPhone stopt het zodra de app niet meer op het scherm staat.

Als je de pagina opnieuw laadt of sluit, eindigt Praten. Staat het nog open op een ander apparaat, kies dan **Daar stoppen en hier starten**.

## Op je horloge

Op een gekoppeld Wear OS-horloge start **Praten** op het hoofdscherm, de tegel **Praten** of de assistentknop die je lang indrukt op het horloge (na de [directe antwoorden](wear-os.md#instant-answers)) de volledige versie van Praten uit de zijbalk. The Machine behandelt de to-do's onder **Voor jou** één voor één en kan concepten en eerdere gesprekken afhandelen, dingen opzoeken, 'doe het' uitvoeren en 'een bug melden'. Als je een to-do op het horloge opent, kun je ook **Praten** kiezen om alleen over die to-do te praten.

Het geluid gaat via de microfoon en luidspreker van het horloge, of via aangesloten Bluetooth-oordopjes als die er zijn. De live sessie loopt via de gekoppelde telefoonapp. Als de telefoon niet is verbonden, zegt het horloge **Telefoon niet verbonden** en start het gesprek niet.

Praten op het horloge telt niet als een concept op het scherm bekijken. Wil je een concept zelf lezen, open het dan op je telefoon of computer.

Voor versturen gelden precies dezelfde regels: concepten worden volledig voorgelezen, inclusief alle Cc's, Bcc's, het onderwerp, bestanden en tekst. Je moet duidelijk akkoord gaan. **Ongedaan maken** telt af op het horlogescherm en via je stem. Concepten die te lang zijn, wachten op het scherm. Op het horloge zie je **Live**, de huidige to-do, **Dempen**, **Beëindigen** en het aftellen van de laatste minuut. Het gesprek gaat door als het scherm uitstaat en eindigt wanneer je gedag zegt. Bekijk de [Wear OS-app voor je horloge](wear-os.md).

## Vraag iets en verstuur pas na akkoord

Vraag bijvoorbeeld 'schrijf een antwoord waarin staat dat donderdag goed uitkomt'. The Machine geeft dit door aan de chat van de to-do, alsof je het zelf hebt getypt. De chat volgt de gebruikelijke regels.

De chat kan ook dingen opzoeken, zoals de openingstijden van een winkel. Je ziet dat The Machine bezig is en kunt ondertussen blijven praten. Zodra het antwoord klaar is, vertelt The Machine het je en laat hij zien waar hij het heeft gevonden.

Zeg dat je een concept wilt versturen. The Machine leest het voor, inclusief de ontvangers, alle Cc's en Bcc's, het onderwerp, eventuele bestanden en de tekst, en vraagt bijvoorbeeld: 'Deze reactie per e-mail naar Sam versturen?' Je kunt je telefoon gewoon op zak houden. Zeg duidelijk ja, bijvoorbeeld 'ja, verstuur maar', en het concept wordt verstuurd.

- The Machine verstuurt precies het concept dat hij heeft voorgelezen. Als hij een persoon, Cc of Bcc, bestand, bedrag, 'niet' of de bestemming van een link heeft overgeslagen, wordt er niets verstuurd en vertelt hij wat hij heeft gemist. Als hij twee keer iets mist, staat het concept voor je klaar op het scherm. Als het concept verandert, leest hij het opnieuw voor en vraagt hij opnieuw om akkoord.
- Een concept dat te lang is om hardop voor te lezen (meer dan 4.000 tekens of meer dan 20 personen), staat voor je klaar op het scherm. Een vraag waarop je niet binnen 3 minuten antwoordt, verloopt.
- Zonder duidelijk akkoord wordt er niets verstuurd.
- Een concept dat je al hebt gezien of gehoord, wordt niet opnieuw voorgelezen. The Machine vraagt alleen bijvoorbeeld: 'Naar Pat versturen?'
- Dit werkt ook voor andere stappen van een to-do, zoals afspraken toevoegen, mensen uitnodigen of een Linear-issue wijzigen. Praten vertelt je wat er gaat gebeuren. Met één keer akkoord kun je meerdere stappen goedkeuren.
- Vraag 'wat heb ik verstuurd?' en The Machine leest het verzonden bericht voor.
- Voor sommige dingen heb je nog steeds het scherm nodig, zoals inloggen, een formulier versturen of iets overdragen aan een teamgenoot. Praten vertelt dat eerst en de knop staat op de kaart.
- Zeg 'verstuur alle klaargezette concepten' en The Machine noemt iedereen in één vraag. Met één keer akkoord verstuurt hij ze allemaal.
- Na je akkoord laat Praten **Ongedaan maken** zien, met een aftelling. Tik erop of zeg 'ongedaan maken' of 'wacht'.
- Na het versturen zegt Praten 'Verstuurd.' De to-do vermeldt **Verstuurd naar** die persoon en toont het tijdstip. Als het niet is gelukt, vertelt Praten waarom. Vraag op elk moment 'is het verstuurd?' en The Machine controleert het. Hij raadt nooit.

Je kunt ook op **Goedkeuren** tikken.

Zeg 'doe het' om The Machine met de to-do te laten beginnen, net als met **Doe het**. Zeg 'een bug melden' om een bugrapport te versturen, net als met **Een bug melden** bij Hulp.

## Een stem kiezen

Kies onder **Instellingen**, **Algemeen** en **Spraakinvoer** een **Stem** en tik op afspelen om die te beluisteren. **Cedar** is de standaardstem. De stem Cove van ChatGPT is niet beschikbaar.

## Een verslag in de chat

Alles wat je zegt, komt onder de regel **Live gepraat** in de chat van de to-do terecht, zodat je het later kunt teruglezen.

**Oefenen met je stem** bij een meetingbriefing (een vroege preview die standaard uitstaat) is de uitzondering. Je oefent met een gesimuleerde gesprekspartner. Er wordt niets bewaard en je kunt niets opzoeken of versturen ([Agenda](calendar.md)).

## Wat je nodig hebt

Live praten gebruikt de stem van OpenAI. Je Machine heeft daarom een van deze dingen nodig:

- Een ChatGPT-login: inbegrepen bij abonnementen waarbij dit beschikbaar is.
- Een OpenAI API-sleutel: OpenAI rekent kosten per minuut. Dat staat op de balk. Als je beide hebt, gebruikt je Machine de sleutel.

Bij **Instellingen**, **Algemeen** en **Spraakinvoer** zie je of Live praten klaar is. Zonder OpenAI wordt de golf niet weergegeven. Je audio gaat vanuit je browser rechtstreeks naar OpenAI.

## Als het niet werkt

- **De microfoon is geblokkeerd**: geef deze site toegang tot de microfoon via de instellingen van je browser.
- **De microfoon staat uit voor The Machine**: zet hem in de desktopapp aan via de instellingen van je computer. Op een Mac: Systeeminstellingen, Privacy en beveiliging, Microfoon.
- **De microfoon kon niet worden gestart**: mogelijk gebruikt een andere app de microfoon. Sluit die app en probeer het opnieuw.
- **Live praten kon niet worden gestart**: controleer je ChatGPT-login of OpenAI-sleutel en probeer het opnieuw.
- **Het starten van Praten duurde te lang** of de AI op je Machine **antwoordt niet**: probeer het over een minuut opnieuw.
- **De verbinding met Live praten is verbroken**: start opnieuw. Wat je hebt gezegd, blijft in de chat staan.
- The Machine zegt dat hij je niet kan verstaan: controleer je microfoon of typ in de chat.
