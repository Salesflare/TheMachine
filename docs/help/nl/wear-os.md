---
title: Wear OS-app voor horloges
area: getting-started
summary: Voeg to-do's met je stem toe, krijg direct antwoord, praat met The Machine, neem meetingnotities op en luister de hele dag (een experiment) vanaf een Wear OS-horloge.
covers: wear-os
code: machine/app/wear.py, machine/voice/voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: 8ba59dca74f71ed5
---
De Wear OS-app wordt meegeleverd met [The Machine voor Android](mobile-app.md) op Google Play (Wear OS 4 en hoger). De app gebruikt de bestaande login op je gekoppelde Android-telefoon. Je hoeft je horloge niet apart te koppelen of in te loggen.

De Machine bewaart geen adres, cookies of inloggegevens op je horloge. Elk verzoek gaat via Google's Wearable Data Layer van het horloge naar de telefoonapp. Je telefoon maakt verbinding met je Machine.

## Instellen

1. Installeer The Machine op je Android-telefoon via Google Play en log in.
2. Open Google Play op je Wear OS-horloge en installeer The Machine onder Apps op je telefoon.
3. Je to-do's komen vanzelf binnen vanaf je telefoon, zonder dat je de telefoonapp hoeft te openen. Tot de eerste to-do's binnenkomen, zie je **Bijwerken…** op je horloge.
4. Optioneel: voeg de tegel **Een to-do toevoegen**, de tegel **Praten**, de tegel **To-do's**, de complicatie **To-do's** aan je wijzerplaat en de tegel **The Machine** toe (de kleine Machine, verderop).

## Een to-do met je stem toevoegen

**Een to-do toevoegen** is de eerste knop op het hoofdscherm van je horloge en heeft een eigen tegel. Druk erop en zeg wat er moet gebeuren. Je horloge luistert meteen. Zodra je stopt met praten, voegt je Machine het toe als to-do, net als **Nieuwe to-do** in de app. **Toegevoegd** toont de titel. Een paar minuten lang kun je met **Ongedaan maken** de to-do verwijderen alsof je hem nooit hebt toegevoegd. Wil je liever typen, druk dan op **Toetsenbord**. De eerste keer vraagt je horloge om toegang tot de microfoon.

Als je telefoon niet in de buurt is, bewaart je horloge de to-do. Zodra je telefoon weer in de buurt is, stuurt het horloge de to-do naar je Machine.

## Direct antwoord

Stel The Machine in als de digitale assistent-app op je horloge die je met lang indrukken opent. Houd de knop lang ingedrukt en stel je vraag. Een paar veelvoorkomende vragen worden in ongeveer een seconde beantwoord op basis van de to-do's en meetings die al op je horloge staan, zonder AI-verzoek:

- 'Wat staat er op mijn lijst?': het aantal to-do's in **Voor jou** en de eerste drie.
- 'Wat staat er hierna op de planning?': de bovenste to-do in **Voor jou**.
- 'Is er iets dringends?': to-do's met een deadline vandaag of een verlopen deadline.
- 'Wanneer is mijn volgende meeting?': de eerstvolgende meeting binnen 24 uur en het tijdstip.
- 'Voeg … toe aan mijn lijst' of 'Herinner me eraan om …': voegt een to-do toe, net als **Een to-do toevoegen**.

Je horloge herkent deze vragen in de eigen taal. Tik op een to-do in het antwoord om die te openen, of tik op **Praten** om verder te gaan. Als je iets anders vraagt, start **Praten** meteen. Stel je vraag daar opnieuw. Als je dezelfde vraag stelt via **Een to-do toevoegen**, krijg je het antwoord in plaats van dat er een to-do wordt aangemaakt.

## Live praten vanaf je pols

Tik op **Praten** op het hoofdscherm of op de tegel **Praten**, of stel via de assistent die je opent door lang indrukken een andere vraag om dezelfde spraakchat te starten als in [Chat](main-chat.md#talk-with-it).

De laatste regels van Chat staan erboven in een rustigere weergave, net als wat je in de app, Slack of Telegram hebt geschreven. Draai aan de kroon om ze te lezen. Ze worden voorgelezen zodra Praten start. Wat er tijdens een spraakchat ergens anders binnenkomt, zie je de volgende keer. Als Praten eindigt, blijven de woorden staan tot je het sluit. Een spraakchat over één to-do begint zonder die regels.

De assistent neemt **Voor jou** stap voor stap door, leest concepten en past ze aan, snoozet ze en markeert ze als gedaan. Hij voegt to-do's toe, zoekt personen, projecten, meetings en beloftes op, onthoudt eerdere gesprekken en ondersteunt opdrachten als “Doe het” en “Meld een bug”. Zie [Live praten](talk-live.md#on-your-watch).

Als een andere app The Machine opent, wacht Praten totdat je op **Praten** tikt.

Open een to-do op je horloge en tik op **Praten** om alleen over die to-do te praten (maximaal 10 minuten; Praten over alles duurt maximaal 30 minuten, met een aftelling in de laatste minuut).

Je horloge gebruikt de microfoon en luidspreker, of een verbonden Bluetooth-koptelefoon als die beschikbaar is. De audio wordt via je gekoppelde Android-telefoon gestreamd. Praat gewoon door om te onderbreken. De microfoon van je horloge staat alleen aan wanneer **Live** is ingeschakeld en het geluid niet is gedempt. Audio wordt nooit opgeslagen. Een actieve activiteit houdt Praten gaande wanneer het scherm uit is. Als je afscheid neemt, wordt Praten beëindigd.

De robot laat zien wie er aan de beurt is: hij luistert als jij praat, spreekt wanneer The Machine antwoord geeft en leest terwijl hij iets opzoekt.

Als de verbinding met je telefoon even wegvalt of de spraakdienst het gesprek beëindigt, toont je horloge **Opnieuw verbinden…** en hervat het dezelfde Praten-sessie. Stond er nog een concept klaar voor je akkoord toen het gesprek eindigde? Dan opent het op je horloge met de knop **Versturen**. Is Praten al geopend op je computer, dan biedt je horloge **Daar stoppen en hier starten** aan.

Berichten met je stem versturen volgt dezelfde regels als op je Machine: het volledige concept wordt hardop voorgelezen (ontvangers, Cc, Bcc, onderwerp, bestanden en tekst), alleen een duidelijk 'ja' verstuurt het bericht en **Ongedaan maken** telt af op het horlogescherm en met je stem. Concepten die te lang zijn, wachten tot je het scherm van je telefoon of computer gebruikt.

Je horloge toont geen concepten en markeert ze niet als gelezen. Je kunt concepten zelf lezen op je telefoon of computer.

## To-do's om je pols

Voeg de complicatie **To-do's** toe aan je wijzerplaat om te zien hoeveel to-do's er in **Voor jou** staan. Het aantal is hetzelfde als bij **Voor jou** in de app. Tik erop om de horloge-app te openen. De tegel **To-do's** toont de titels van de drie bovenste to-do's. De horloge-app toont alles in **Voor jou**, in dezelfde volgorde als in de app. Verzoeken vanuit je Fleet en to-do's na de eerste 100 blijven op je telefoon. Onderaan de lijst staat hoeveel het er zijn.

Tik op een to-do om de titel, een samenvatting van één regel en de deadline te lezen ('Morgen deadline', 'Do deadline'). Tik daarna op **Praten**, **Als gedaan markeren** of **Snoozen**. Je kunt niet rechtstreeks versturen vanaf je horloge. Versturen kan alleen via het voorlezen en bevestigen in Praten, of vanaf je telefoon of computer.

Om batterij te besparen, controleert je horloge niet op vaste tijden of er updates zijn. Je telefoon stuurt nieuwe to-do's naar het horloge zodra je Machine een update verstuurt, na een actie en elke 15 minuten zolang er een horloge is gekoppeld, zelfs als de telefoonapp is gesloten. Als je de horloge-app, tegel of complicatie opent en de to-do's ouder zijn, vraagt je horloge om nieuwe to-do's op je telefoon.

## De kleine Machine

Voeg de tegel **The Machine** toe om de robot van je Machine om je pols te zien. Zijn ledgezicht laat zien hoe het gaat: kalm met een aantal dingen die aandacht nodig hebben, af en toe nadenkend terwijl hij aan **Doe het** werkt, blij als alles is gedaan en slapend als je telefoon is uitgelogd of nog niet heeft gereageerd. Tik erop om de horloge-app te openen.

Als hij in slaap valt omdat je telefoon niet reageerde, probeert hij het vanzelf opnieuw en wordt hij wakker zodra je telefoon reageert. Je hoeft de app niet te openen.

Op andere wijzerplaten is onze complicatie **To-do's**: het aantal dingen dat aandacht nodig heeft. Die werkt op elke wijzerplaat.

### De wijzerplaat van The Machine

Op Wear OS 6 heeft de horloge-app een eigen wijzerplaat. Die verschijnt in de lijst met wijzerplaten zodra je de app installeert, maar je wijzerplaat verandert niet vanzelf. Daarvoor moet je hem zelf kiezen. Tik op **De wijzerplaat van The Machine gebruiken** onderaan in de horloge-app, of houd je wijzerplaat ingedrukt en kies **The Machine**. Wear OS vraagt één keer of de app je wijzerplaat mag aanpassen. Als je nee hebt gezegd, kies je de wijzerplaat zelf uit de lijst.

De knop wordt alleen getoond als je deze wijzerplaat nog niet gebruikt.

De wijzerplaat toont de tijd en datum, de kleine Machine in het midden met een badge voor wat aandacht nodig heeft en onderaan je batterijniveau. The Machine is onderdeel van de wijzerplaat en geen complicatie die je kunt vervangen. Tik erop om de horloge-app te openen. Als alles is gedaan, viert hij dat en daarna rust hij uit om batterij te besparen.

Als iets aandacht nodig heeft, neemt hij steeds één houding aan en beweegt hij een beetje wanneer je naar je horloge kijkt: zwaaien, lezen, rekken, koffie drinken of naar muziek luisteren. Elke drie minuten neemt hij een andere houding aan. Laat op de avond gaapt hij en kiest hij rustige houdingen. In het weekend komt er een vlinder langs.

Als je Machine aan **Doe het** werkt, is hij af en toe aan het werk: hij typt, denkt na of leest de krant. Het aantal blijft staan. Hij stopt zodra het werk klaar is, of na 10 minuten als het langer duurt.

Je kiest zelf wat de twee ringen aan de zijkanten tonen. Standaard tonen ze het weer (of je stappen als er geen weergegevens zijn) en je hartslag. Houd de wijzerplaat ingedrukt en tik op **Aanpassen** om de ringen te wijzigen. Tik op een ring om de bijbehorende app te openen. De hartslagring opent de hartslagapp van je horloge.

Vlak nadat je horloge is opgestart, toont de rechterring je hartslag, of -- totdat je horloge je keuze heeft geladen. Als je daar **Leeg** hebt gekozen, verschijnt je hartslag na het opnieuw opstarten van je horloge weer.

Op een scherm dat altijd aan staat, wordt de wijzerplaat grijs en donker: zonder gloed, kleur of beweging. De kleine Machine behoudt zijn houding en stemming: kalm met zijn aantal, juichend of slapend. De tijd, batterij, ringen en het aantal to-do's blijven bijgewerkt.

## Meetingnotities opnemen

Tik op **Meeting opnemen** op je horloge (of op de tegel **Praten**). Op het scherm staat een herinnering om de mensen in de meeting te vertellen dat de opname aanstaat. De opname begint pas nadat je op **Opname starten** tikt.

Tijdens de opname toont je horloge een timer die live meeloopt, de knoppen **Pauzeren** en **Stoppen**, en een indicator op de wijzerplaat. Je kunt maximaal 2 uur opnemen. Met **Pauzeren** zet je de microfoon uit en stopt de timer. Met **Hervatten** ga je verder met dezelfde opname.

Is de batterij van je horloge leeggeraakt, is het opnieuw opgestart of is het tussendoor bijgewerkt? De notities worden gemaakt op basis van wat er tot dat moment is opgenomen (maximaal de laatste halve minuut). Dat gebeurt zodra je horloge weer aanstaat en in de buurt van je telefoon is. Open The Machine op je horloge om de opname meteen te versturen.

De audio wordt in fragmenten van 30 seconden naar je telefoon gestreamd. Je Machine schrijft de audio uit zoals beschreven bij [Spraakinvoer](voice-input.md), koppelt de opname aan de meeting in je agenda waarmee die overlapt en maakt meetingnotities en opvolgto-do's. Als er meerdere meetings overlappen, krijgt een meeting met andere mensen voorrang op een meeting waar je alleen aan deelneemt. Een meeting met een Zoom-, Meet- of Teams-link krijgt voorrang op een meeting zonder link. Als er geen duidelijke meeting is, worden de notities opgeslagen als persoonlijk.

Als de notities klaar zijn, tonen je telefoon en horloge **Notities klaar**. Er wordt een to-do aangemaakt met de volledige samenvatting: **Notities van je opname van 14:02** (of **Notities van** de naam van de meeting). Met **Notities lezen** open je de notities. Een vervolgstap waar niemand anders mee aan de slag is gegaan, is voor jou. Als de gebruikslimiet van je AI is bereikt, verschijnen de notities zodra die periode voorbij is, binnen 3 dagen.

De audio wordt van zowel je horloge als je telefoon verwijderd zodra je Machine bevestigt dat hij elk fragment heeft ontvangen. Er wordt niets gedeeld met derden buiten de AI-provider die je op je Machine hebt ingesteld.

## De hele dag luisteren

Dit is een experiment dat standaard uitstaat. Je kunt het zelf inschakelen met `"wear_listen_all_day": true` in de `config.json` van je Machine. Het is nergens anders beschikbaar. Daarna toont het hoofdscherm van je horloge **De hele dag luisteren**.

Wanneer je horloge luistert, staat **De hele dag aan het luisteren** bovenaan het hoofdscherm, met een rode stip. Ook toont de wijzerplaat het pictogram voor een actieve opname. Met één tik pauzeer je het luisteren en zet je de microfoon uit. Met **Stoppen met luisteren** beëindig je het luisteren.

Je horloge bewaart alleen stemmen: geluid met de toonhoogte van iemand die praat en de toonhoogtewisselingen van een stem. Elk spraakfragment, dat eindigt na een minuut stilte of na 10 minuten, wordt naar je Machine gestuurd. Een fragment tijdens een meeting in je agenda wordt toegevoegd aan de notities van die meeting.

De rest wordt stilletjes bewaard als gesprekken. Fragmenten die een paar minuten of korter na elkaar zijn opgenomen, worden samengevoegd tot één gesprek met één transcriptie en één set notities. Ze zijn beschikbaar in Zoeken, je Graph en je geheugen, net als je andere bronnen, maar er wordt geen to-do 'Notities van je opname' van gemaakt. Alleen een echte vervolgstap wordt een to-do, bijvoorbeeld iets wat je hebt beloofd of iemand je heeft gevraagd. Het gesprek wordt dan als bron toegevoegd.

Elk gesprek verschijnt ook als dunne lijn in je [Agenda](calendar.md#conversations-outside-a-meeting). Daar kun je het openen of verwijderen. Vraag [Chat](main-chat.md): ‘Waar heb ik het gisteravond over gehad?’ Je Machine vat de gesprekken dan samen.

Stilte, geluiden zoals geritsel, voetstappen of verkeer, een constant gezoem zoals van een ventilator of koelkast en korte geluiden verlaten je horloge nooit. Dat geldt ook voor fragmenten met maar een beetje stemgeluid en muziek met bijna geen stiltes, zoals veel popmuziek. Gesprekken op tv en gesprekken met zacht afgespeelde muziek op de achtergrond worden bewaard. Een gesprek boven muziek die bijna even hard staat, wordt mogelijk niet bewaard. De audio van elk fragment wordt van je horloge en telefoon verwijderd zodra je Machine het heeft ontvangen.

Na een app-update, een herstart van je horloge of als je horloge de app stopt om geheugen te besparen, kan Android de microfoon niet automatisch weer inschakelen. Je horloge toont dan **Luisteren gestopt na een update** (of na een herstart) op de wijzerplaat en in meldingen. Met één tik start je het luisteren opnieuw. Als je het luisteren hebt gepauzeerd of gestopt, blijft dat zo en wordt er niets getoond.

Een open microfoon kost batterij. Daarom neemt je horloge alleen af en toe geluid op als het stil is: elke 5 seconden luistert het een halve seconde, met de microfoon uit en het horloge tussendoor in slaapstand. Zodra het iets hoort dat een stem kan zijn, blijft de microfoon aan totdat het spraakfragment is afgelopen. Daardoor mis je meestal de eerste 2 of 3 seconden van een gesprek, soms wel 5 seconden. Korte opmerkingen werden toch al niet bewaard.

De microfoon wordt ook automatisch uitgezet als je het horloge niet om je pols hebt, in bedtijdmodus of in theatermodus. Het hoofdscherm toont dan **Niet om je pols: microfoon uit** of **Bedtijd: microfoon uit**. Zodra je het horloge weer omdoet, gaat het luisteren automatisch verder. Niet elk horloge laat apps weten wanneer je het afdoet.

Om minder data te versturen, verkleint je horloge de audio tot ongeveer een tiende van het oorspronkelijke formaat (met een bijgewerkte telefoonapp). Het verstuurt de audio in bundels om de paar minuten in plaats van elke 30 seconden, en meteen wanneer het horloge wordt opgeladen. Daardoor zijn de notities een paar minuten later klaar.

Een tweede experiment, `"listen_richer_notes": true`, maakt de notities uitgebreider. Een fragment wordt alleen gekoppeld aan een meeting waaraan je deelneemt, nooit aan een meeting die je hebt geweigerd, een meeting van een collega op een gedeelde agenda waaraan je zelf niet deelneemt of een focusblok. Als er een eigen transcriptie van die meeting is, bijvoorbeeld van Google Meet, Zoom of een andere meetingapp, worden de notities na afloop van de meeting op basis daarvan geschreven.

Als dit experiment aanstaat, krijgt een gesprek buiten een meeting een korte titel die het onderwerp beschrijft, in plaats van 'Gesprek'.

Een derde experiment, `"listen_voice_labels": true`, geeft aan wie wat heeft gezegd. Je Machine maakt zelf onderscheid tussen de sprekers: jouw bijdragen worden weergegeven als 'Jij', die van anderen als 'Spreker 2', 'Spreker 3' enzovoort. De notities koppelen elke belofte aan degene die hem heeft gedaan. Als duidelijk is wie iemand is op basis van de gastenlijst of een naam die hardop wordt gezegd, gebruiken de notities die naam.

Je Machine leert je stem alleen kennen via je eigen spraakinvoer. Gebruik die eerst in totaal ongeveer een minuut. Wat je Machine leert, blijft op je Machine. Met **Instellingen**, **Algemeen**, **Je stem**, **Verwijderen** wis je die gegevens. Andere sprekers worden alleen bewaard tijdens de verwerking van een fragment en nooit opgeslagen. Hiervoor verlaat geen audio je Machine. De sprekerlabels kunnen soms onjuist zijn, vooral bij korte opmerkingen.

Onder **Stoppen met luisteren** toont je horloge na 15 minuten het batterijverbruik per uur. Daarna toont het het batterijniveau toen het luisteren begon en het huidige niveau. De tijd aan de oplader telt niet mee: de meting begint opnieuw zodra je het horloge van de oplader haalt. Nadat je het luisteren stopt, blijft de laatste meting staan. Vertel de mensen om je heen wanneer het luisteren aanstaat.

## Als je telefoon niet in de buurt is

Als je telefoon niet in de buurt is, toont je horloge **Telefoon niet verbonden**. Voor live **Praten** is je telefoon nodig. Praten start pas zodra de verbinding is hersteld. Acties zoals **Een to-do toevoegen**, **Als gedaan markeren** en **Snoozen**, en opgenomen meetingfragmenten, blijven privé in de wachtrij op je horloge staan. Zodra je telefoon weer verbinding heeft, worden ze automatisch verstuurd. Als je Machine niet bereikbaar is, blijven ze in de wachtrij staan en wordt het opnieuw geprobeerd.

Een opname die nog moet worden verstuurd, wordt nooit automatisch verwijderd. **Meeting opnemen** toont de opname met **Nu versturen** en **Weggooien**.

Alles wat in de wachtrij staat, hoort bij de Machine waarop je telefoon was ingelogd toen je het maakte. Als je telefoon nu op een andere Machine is ingelogd, verwijdert je horloge het uit de wachtrij en laat het je dat weten, in plaats van het naar die andere Machine te versturen.
