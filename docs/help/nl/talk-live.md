---
title: Live praten
area: cards
summary: Een gesproken gesprek met The Machine over een to-do, met de stem van OpenAI. Het werkt in de chat van de to-do. Een concept wordt pas verstuurd nadat je ermee akkoord bent gegaan.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: a190d5f07f092db7
---
## Een gesprek starten

Tik in de chat van een to-do op de golf naast de microfoon en geef toestemming voor de microfoon als daarom wordt gevraagd. Zodra de balk **Live** aangeeft, kun je praten alsof je aan het bellen bent. The Machine antwoordt hardop. Praat erdoorheen om hem te onderbreken.

Hij kent deze to-do: de berichten, het concept en de chat. Ook kan hij je andere to-do's opzoeken. Zeg bijvoorbeeld 'markeer dit als gedaan', 'snooze dit tot morgen om 9 uur' of 'niet nodig' en hij voert het uit. Zeg meteen daarna 'nee, niet dat' om het ongedaan te maken. Met 'morgen' bedoelt hij de dag erna, ook in het weekend. Hij vertelt op welke dag de to-do terugkomt. De tijden volgen de tijdzone van je [Werkuren](work-hours.md).

Hij luistert in de taal van de app en in de talen die je browser opgeeft. Op een gehoste Machine met de nieuwere stem spreekt hij één taal: de taal die is ingesteld bij Spraakinvoer, of anders die van de app. Vraag om een andere taal en hij schakelt over. Op hoesten, lawaai en andere talen reageert hij niet. Die komen ook niet in het transcript.

De balk bevat **Dempen** en **Beëindigen**. Zeg gedag en het gesprek eindigt vanzelf. Een gesprek duurt maximaal 10 minuten. In de laatste minuut zie je een aftelling. Start opnieuw om verder te gaan.

## Praten over al je to-do's

Tik op **Praten** in de zijbalk (op een telefoon vind je dit in het menu). The Machine vertelt hoeveel to-do's er klaarstaan en behandelt de to-do's onder **Voor jou** één voor één, in de volgorde van je lijst. Hij laat weten wanneer een to-do met de status **Aan het voorbereiden…** klaar is.

Praten heeft een eigen pagina. De to-do waar hij mee bezig is, staat bovenaan, met het concept en **Chat openen**. Terwijl je Machine aan die to-do werkt, zie je hem onderaan met daaronder wat hij doet, bijvoorbeeld 'Het concept schrijven'.

Vraag hem een concept voor te lezen, aan te passen, te snoozen, als gedaan te markeren of naar de volgende to-do te gaan. Wat je over een to-do zegt, komt in de chat ervan terecht. Tijdens een pauze vertelt hij over nieuwe to-do's. Zeg 'voeg een to-do toe om...' om er een toe te voegen zonder je plek te verliezen.

Bij het opruimen van spam of nieuwsbrieven noemt hij elke e-mail in een paar woorden en vraagt hij wat ermee moet gebeuren. Antwoord zoals je tegen iemand zou antwoorden: 'allemaal spam', 'bewaar de tweede' of 'overslaan' om die te laten staan. Hij herhaalt je keuzes en slaat ze pas op nadat je duidelijk ja hebt gezegd, bijvoorbeeld met **Keuzes bewaren**. Daarvoor verandert er niets.

Een stap die hij niet met je stem kan uitvoeren, zoals Behouden of Annuleren bij abonnementen, inloggen of een concept dat je moet kopiëren, geeft hij aan als iets waarvoor je het scherm nodig hebt. Daarna gaat hij verder. To-do's als gedaan markeren en snoozen werkt wel.

Vraag naar een persoon, organisatie, project, meeting of belofte en hij zoekt die op en laat die zien. Hij kan de berichten voorlezen die net vóór en na een bericht kwamen, of berichten opnoemen aan de hand van de afzender en het tijdstip. Hij kan ook to-do's afwijzen, hernoemen of opnieuw openen, ook to-do's onder **Gedaan / afgewezen**. Voor andere vragen geeft hij ze door aan de chat van een nieuwe to-do en vertelt hij je het antwoord.

Hij onthoudt eerdere gesprekken met je. Vraag bijvoorbeeld 'wat heb ik besloten over de offsite?' en hij vertelt het je, inclusief wanneer je dat zei. Alleen Praten in de zijbalk kan dit.

Ondertussen kun je andere pagina's gebruiken. De balk blijft onderaan staan en met **Praten** ga je terug. Dit gesprek duurt maximaal 30 minuten. Op computers en Android blijft het op de achtergrond doorgaan. Op een iPhone stopt het zodra de app niet meer op het scherm staat.

Als je de pagina opnieuw laadt of sluit, eindigt Praten. Staat het nog open op een ander apparaat? Kies dan **Daar stoppen en hier starten**.

## Op je horloge

Op een gekoppeld Wear OS-horloge start **Praten** op het hoofdscherm, de tegel **Praten** of de assistentknop die je lang ingedrukt houdt op het horloge (na de [directe antwoorden](wear-os.md#instant-answers)) de volledige Praten-functie van de zijbalk. Die behandelt de to-do's onder **Voor jou** één voor één en kan concepten, zoekopdrachten, eerdere gesprekken, 'doe het' en 'een bug melden' afhandelen. Als je een to-do op het horloge opent, kun je ook **Praten** kiezen om alleen die to-do te bespreken.

De audio gebruikt de microfoon en luidspreker van het horloge, of verbonden Bluetooth-oortjes als die beschikbaar zijn. De livesessie loopt via de gekoppelde telefoonapp. Als de telefoon geen verbinding heeft, meldt het horloge **Telefoon niet verbonden** en start de sessie niet.

Praten op het horloge telt niet als een concept op het scherm bekijken. Wil je er zelf een lezen, open het dan op je telefoon of computer.

Voor versturen gelden precies dezelfde regels: concepten worden volledig voorgelezen, inclusief alle Cc's, Bcc's, het onderwerp, bestanden en tekst. Je moet duidelijk ja zeggen. **Ongedaan maken** telt af op het horlogescherm en via je stem. Concepten die te lang zijn, blijven op het scherm staan. Het horloge toont **Live**, de huidige to-do, **Dempen**, **Beëindigen** en de aftelling van de laatste minuut. Het blijft werken als het scherm uit staat en eindigt wanneer je gedag zegt. Bekijk de [Wear OS-app voor horloges](wear-os.md).

## Vraag om iets en verstuur met een ja

Vraag om iets, bijvoorbeeld 'schrijf een antwoord waarin je zegt dat donderdag goed uitkomt', en The Machine geeft je verzoek door aan de chat van de to-do, alsof je het zelf hebt getypt. De chat volgt de gebruikelijke regels.

De chat kan ook dingen opzoeken, zoals de openingstijden van een winkel. Je ziet dat hij bezig is en kunt ondertussen blijven praten. Zodra het antwoord klaar is, vertelt The Machine het je en laat hij zien waar hij het heeft gevonden.

Zeg dat je een concept wilt versturen. The Machine leest het voor (de ontvangers, inclusief alle Cc's en Bcc's, het onderwerp, eventuele bestanden en de tekst) en vraagt bijvoorbeeld: 'Deze reactie per e-mail naar Sam versturen?' Je kunt je telefoon gewoon in je zak laten. Zeg duidelijk ja, bijvoorbeeld 'ja, versturen', en het concept wordt verstuurd.

- Hij verstuurt precies het concept dat hij heeft voorgelezen. Als hij een persoon, een Cc of Bcc, een bestand, een bedrag, een 'niet' of de bestemming van een link heeft overgeslagen, wordt er niets verstuurd en vertelt hij wat hij heeft gemist. Mist hij iets twee keer, dan blijft het concept op het scherm staan. Verandert het concept, dan leest hij het opnieuw voor en vraagt hij opnieuw om bevestiging.
- Een concept dat te lang is om hardop voor te lezen (meer dan 4.000 tekens of meer dan 20 personen) blijft op het scherm staan. Als je niet binnen 3 minuten antwoordt, verloopt de vraag.
- Zonder duidelijk ja wordt er niets verstuurd. Je ja moet antwoord geven op de vraag over versturen: ja zeggen op 'Wil je dat ik het nog een keer voorlees?' verstuurt het niet.
- Een concept dat je al hebt gezien of gehoord, wordt niet opnieuw voorgelezen. Hij vraagt alleen bijvoorbeeld: 'Naar Pat versturen?'
- Dit werkt ook voor andere stappen van een to-do, zoals afspraken toevoegen, mensen uitnodigen en een Linear-issue aanpassen. Praten vertelt wat er gaat gebeuren. Met één ja kun je meerdere acties goedkeuren.
- Vraag 'wat heb ik verstuurd?' en hij leest het verzonden bericht voor.
- Voor sommige dingen heb je nog steeds het scherm nodig, zoals inloggen, een formulier indienen of iets overdragen aan een teamgenoot. Praten vertelt dat eerst. De knop staat op de kaart.
- Zeg 'verstuur alle klaargezette berichten' en hij noemt iedereen in één vraag. Met één ja verstuurt hij ze allemaal.
- Na je ja toont Praten **Ongedaan maken** met een aftelling. Tik erop of zeg 'ongedaan maken' of 'wacht'.
- Na het versturen zegt Praten 'Verstuurd.' De to-do toont **Verstuurd naar** die persoon, met het tijdstip. Als het niet is gelukt, vertelt Praten waarom. Vraag op elk moment 'is het verstuurd?' en hij controleert het, zonder te gokken.

Tik op **Goedkeuren** werkt ook.

Zeg 'doe het' om The Machine aan de to-do te laten beginnen, net als met **Doe het**. Zeg 'een bug melden' om een bugrapport te versturen, net als met **Een bug melden** bij Help.

## Een stem kiezen

Kies bij **Instellingen**, **Algemeen**, onder **Spraakinvoer** een **Stem** en tik op afspelen om die te horen. **Cedar** is de standaardstem. De stem Cove van ChatGPT is niet beschikbaar.

## Een verslag in de chat

Alles wat je zegt, komt in de chat van de to-do te staan, onder een regel met **Live gepraat**, zodat je het later kunt teruglezen.

**Oefenen met je stem** bij een meetingbriefing (een vroege preview die standaard uitstaat) is een uitzondering. Je oefent dan met een gesimuleerde gesprekspartner. Er wordt niets bewaard en er kunnen geen dingen worden opgezocht of verstuurd ([Agenda](calendar.md)).

## Wat je nodig hebt

Op een Machine die wij hosten, werkt Live praten met elke AI. Je krijgt 60 minuten per maand.

- De eerste keer vraagt de app of je stem naar Microsoft Azure mag worden gestuurd.
- Bij **Instellingen**, **Algemeen**, **Spraakinvoer** zie je hoeveel minuten je nog hebt. Praten laat het weten wanneer er nog 10 minuten over zijn.
- Op de 1e krijg je nieuwe minuten. Tot die tijd kun je de microfoon in een chat blijven gebruiken.
- Met je eigen OpenAI API-sleutel gaat Praten verder met die sleutel zodra de minuten op zijn. OpenAI rekent per minuut af en de balk vermeldt dat.

Op je eigen computer heeft je Machine een van de volgende dingen nodig:

- Een ChatGPT-login: inbegrepen bij abonnementen die dit aanbieden.
- Een OpenAI API-sleutel: OpenAI rekent per minuut af en de balk vermeldt dat. Als je beide hebt, gebruikt je Machine de sleutel.

Bij **Instellingen**, **Algemeen**, **Spraakinvoer** zie je of Live praten klaar is. Zonder OpenAI verschijnt de golf niet. Na een herstart of een nieuwe login kan het een minuut of twee duren voordat die terugkomt. Je audio gaat vanuit je browser rechtstreeks naar OpenAI, of naar Microsoft Azure voor de inbegrepen minuten.

## Als het niet werkt

- **De microfoon is geblokkeerd**: geef deze site toestemming voor de microfoon via de instellingen van je browser.
- **De microfoon staat uit voor The Machine**: zet hem aan via de instellingen van je computer. Op een Mac: Systeeminstellingen, Privacy en beveiliging, Microfoon.
- **De microfoon kon niet worden gestart**: mogelijk gebruikt een andere app de microfoon. Sluit die app en probeer het opnieuw.
- **Live praten kon niet worden gestart**: controleer je ChatGPT-login of OpenAI-sleutel en probeer het opnieuw.
- **Het duurde te lang om Praten te starten** of de AI op je Machine **antwoordt niet**: probeer het over een minuut opnieuw.
- **Live praten heeft geen verbinding meer**: start opnieuw. Wat je hebt gezegd, blijft in de chat staan.
- Als hij zegt dat hij je woorden niet kan verstaan, controleer dan je microfoon of typ in de chat.
