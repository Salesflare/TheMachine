---
title: Live praten
area: cards
summary: Een gesproken gesprek met The Machine over een to-do, met de stem van OpenAI. Het werkt in de chat van de to-do en verstuurt een concept pas nadat je daarvoor akkoord geeft.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: cfbde93b139101d7
---
## Een gesprek starten

Tik in de chat van een to-do op de golf naast de microfoon en geef toegang tot de microfoon als daarom wordt gevraagd. Praat zodra de balk **Live** aangeeft, net als tijdens een telefoongesprek. The Machine antwoordt hardop. Praat erdoorheen om hem te onderbreken.

Hij kent deze to-do: de berichten, het concept en de chat. Ook kan hij je andere to-do's opzoeken. Zeg "markeer dit als gedaan", "snooze tot morgen om 9 uur" of "niet nodig" en hij voert het uit. Zeg meteen daarna "nee, niet die" om het ongedaan te maken. Tijden volgen de tijdzone van je [Werkuren](work-hours.md).

Hij luistert in de taal van de app en in de talen die je browser vermeldt. Op hoesten, lawaai en andere talen reageert hij niet. Die komen ook niet in het transcript.

De balk bevat **Dempen** en **Beëindigen**. Zeg gedag en het gesprek wordt vanzelf beëindigd. Een gesprek duurt maximaal 10 minuten. In de laatste minuut zie je een aftelling. Start opnieuw om verder te gaan.

## Praat met al je to-do's

Tik op **Praten** in de zijbalk, of in het menu op je telefoon. The Machine vertelt hoeveel to-do's er zijn en behandelt de to-do's onder **Voor jou** één voor één, in de volgorde van je lijst. Hij laat weten wanneer een to-do met de status **Aan het voorbereiden…** klaar is.

Praten heeft een eigen pagina. De to-do waar je mee bezig bent staat bovenaan, met het concept en **Chat openen**.

Vraag hem om een concept voor te lezen of aan te passen, een to-do te snoozen of als gedaan te markeren, of om naar de volgende te gaan. Wat je over een to-do zegt, komt in de chat ervan terecht. Tijdens een pauze vertelt hij over nieuwe to-do's. Zeg "voeg een to-do toe voor..." om er een toe te voegen zonder je plek kwijt te raken.

Bij het opruimen van spam of nieuwsbrieven noemt hij elke e-mail in een paar woorden en vraagt hij wat hij ermee moet doen. Antwoord zoals je tegen iemand zou antwoorden: "alles spam", "bewaar de tweede" of "overslaan" om die te laten staan. Hij leest je keuzes voor en bewaart ze pas nadat je duidelijk akkoord hebt gegeven, bijvoorbeeld met **Keuzes bewaren**. Tot dat moment verandert er niets.

Als hij een stap niet met zijn stem kan uitvoeren, zoals **Behouden** of **Annuleren** bij abonnementen, inloggen of een concept dat je moet kopiëren, zegt hij dat je daarvoor het scherm nodig hebt en gaat hij verder. Een to-do als gedaan markeren en snoozen kan wel.

Vraag naar een persoon, organisatie, project, meeting of belofte. Hij zoekt het op en laat het zien. Hij kan lezen wat er vlak voor en na een bericht is gezegd, of berichten opnoemen met de afzender en het tijdstip. Ook kan hij to-do's afwijzen, hernoemen of opnieuw openen, waaronder to-do's onder **Gedaan / afgewezen**. Voor andere vragen stuurt hij die door naar de chat van een nieuwe to-do en vertelt hij je het antwoord.

Hij onthoudt wat jullie eerder hebben besproken. Vraag bijvoorbeeld "wat had ik besloten over de offsite?" en hij vertelt het je, inclusief wanneer je dat zei. Alleen Praten in de zijbalk kan dit.

Je kunt ondertussen andere pagina's openen. De balk blijft onderaan staan en **Praten** brengt je terug. Dit gesprek duurt maximaal 30 minuten. Op computers en Android gaat het op de achtergrond door. Op een iPhone stopt het zodra de app niet meer op het scherm staat.

## Op je horloge

Op een gekoppeld Wear OS-horloge start **Praten** op het hoofdscherm, de tegel **Praten** of de assistentknop van het horloge die je ingedrukt houdt (na de [directe antwoorden](wear-os.md#instant-answers)) de volledige functie Praten uit de zijbalk. Die behandelt de to-do's onder **Voor jou** één voor één, en kan concepten verwerken, dingen opzoeken, eerdere gesprekken raadplegen, "do it" uitvoeren en "report a bug" doen. Als je een to-do op het horloge opent, kun je ook **Praten** kiezen om alleen die to-do te bespreken.

Het geluid wordt opgenomen met de microfoon van het horloge en afgespeeld via de luidspreker van het horloge, of via verbonden Bluetooth-oordopjes als die aanwezig zijn. De livesessie loopt via de gekoppelde telefoonapp. Als de telefoon niet is verbonden, geeft het horloge **Telefoon niet verbonden** weer en start de sessie niet.

Praten op het horloge geldt niet als een concept op het scherm bekijken. Open het op je telefoon of computer om het zelf te lezen.

Voor versturen gelden precies dezelfde regels: concepten worden volledig voorgelezen, inclusief elke Cc, Bcc, onderwerpregel, elk bestand en alle tekst. Je moet duidelijk akkoord geven. **Ongedaan maken** telt af op het scherm van het horloge en via je stem. Concepten die te lang zijn, blijven op het scherm wachten. Op het horloge zie je **Live**, de huidige to-do, **Dempen**, **Beëindigen** en de aftelling van de laatste minuut. De sessie gaat door met het scherm uit en wordt beëindigd als je gedag zegt. Bekijk de [Wear OS-app voor je horloge](wear-os.md).

## Vraag iets en verstuur na akkoord

Vraag bijvoorbeeld "schrijf een antwoord waarin je zegt dat donderdag uitkomt". The Machine stuurt je verzoek naar de chat van de to-do, alsof je het daar zelf hebt getypt. De chat volgt de gebruikelijke regels.

De chat kan ook dingen opzoeken, zoals de openingstijden van een winkel. Je ziet dat hij bezig is en kunt ondertussen blijven praten. Zodra het antwoord klaar is, vertelt The Machine het je en laat hij zien waar hij het heeft gevonden.

Zeg dat je een concept wilt versturen. The Machine leest het voor (de ontvanger, elke Cc en Bcc, het onderwerp, eventuele bestanden en de tekst) en vraagt bijvoorbeeld: "Deze reactie per e-mail naar Sam versturen?" Je kunt je telefoon in je zak laten. Geef duidelijk akkoord, bijvoorbeeld met "ja, versturen", en het concept wordt verstuurd.

- Hij verstuurt precies het concept dat hij heeft voorgelezen. Als hij een persoon, Cc of Bcc, bestand, bedrag, "niet" of de bestemming van een link heeft overgeslagen, wordt er niets verstuurd. Hij vertelt je wat hij heeft gemist. Mist hij iets twee keer, dan blijft het concept op het scherm wachten. Als het concept verandert, leest hij het opnieuw voor en vraagt hij opnieuw om akkoord.
- Een concept dat te lang is om hardop voor te lezen (meer dan 4,000 tekens of meer dan 20 personen) blijft op het scherm wachten. Een vraag waarop je niet binnen 3 minuten antwoordt, verloopt.
- Zonder duidelijk akkoord wordt er niets verstuurd.
- Een concept dat je al hebt gezien of gehoord, leest hij niet opnieuw voor. Hij vraagt alleen bijvoorbeeld: "Versturen naar Pat?"
- Zeg "verstuur alle klaargezette concepten" en hij noemt iedereen in één vraag. Met één keer akkoord verstuurt hij ze allemaal.
- Na je akkoord toont Praten **Ongedaan maken** met een aftelling. Tik erop of zeg "ongedaan maken" of "wacht".
- Na het versturen zegt Praten "Verstuurd." De to-do toont **Verstuurd naar** die persoon, met het tijdstip. Als het versturen niet is gelukt, vertelt Praten waarom. Vraag op elk moment "is het verstuurd?". Hij controleert het en gokt nooit.

Je kunt ook op **Goedkeuren** tikken.

Zeg "do it" om The Machine met de to-do aan de slag te laten gaan, net als met **Doe het**. Zeg "report a bug" om een bugrapport te versturen, net als met **Een bug melden** in Help.

## Een stem kiezen

Kies onder **Instellingen**, **Algemeen** en **Spraakinvoer** een **Stem** en tik op afspelen om die te horen. **Cedar** is de standaardstem. De Cove-stem van ChatGPT is niet beschikbaar.

## Een verslag in de chat

Alles wat wordt gezegd, komt in de chat van de to-do onder de regel **Live gepraat**, zodat je het later kunt teruglezen.

## Wat je nodig hebt

Live praten gebruikt de stem van OpenAI. Je Machine heeft daarom een van deze dingen nodig:

- Een ChatGPT-login: inbegrepen bij abonnementen waarbij deze functie beschikbaar is.
- Een OpenAI API-sleutel: OpenAI brengt kosten per minuut in rekening. De balk vermeldt dat. Als je beide hebt, gebruikt je Machine de sleutel.

Onder **Instellingen**, **Algemeen** en **Spraakinvoer** zie je of Live praten klaar is. Zonder OpenAI wordt de golf niet weergegeven. Je audio gaat rechtstreeks vanuit je browser naar OpenAI.

## Als het niet werkt

- **De microfoon is geblokkeerd**: geef deze site toegang tot de microfoon via de instellingen van je browser.
- **De microfoon is uitgeschakeld voor The Machine**: schakel hem in via de instellingen van je computer. Op een Mac: Systeeminstellingen, Privacy en beveiliging, Microfoon.
- **De microfoon kon niet starten**: mogelijk gebruikt een andere app de microfoon. Sluit die app en probeer het opnieuw.
- **Live praten kon niet starten**: controleer je ChatGPT-login of OpenAI-sleutel en probeer het opnieuw.
- **Praten duurde te lang om te starten** of de AI op je Machine **reageert niet**: probeer het over een minuut opnieuw.
- **Live praten heeft de verbinding verloren**: start opnieuw. Wat er is gezegd, blijft in de chat staan.
- Hij zegt dat hij je niet kan verstaan: controleer je microfoon of typ in de chat.
