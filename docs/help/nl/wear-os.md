---
title: Wear OS-app
area: getting-started
summary: Voeg to-do’s toe met je stem, krijg direct antwoord, praat met The Machine, neem meetingnotities op en luister de hele dag (een experiment) vanaf een Wear OS-horloge.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: 6d163c2abb6684f1
---
De Wear OS-app wordt meegeleverd met [The Machine voor Android](mobile-app.md) op Google Play (Wear OS 4 en hoger). De app gebruikt de bestaande login van je gekoppelde Android-telefoon. Je hoeft je horloge niet apart te koppelen of in te loggen.

Je Machine-adres, cookies en inloggegevens worden nooit op je horloge bewaard. Elk verzoek gaat via Google's Wearable Data Layer van je horloge naar de telefoonapp. Je telefoon communiceert vervolgens met je Machine.

## Instellen

1. Installeer The Machine op je Android-telefoon via Google Play en log in.
2. Open Google Play op je Wear OS-horloge en installeer The Machine via Apps op je telefoon.
3. Je to-do’s komen vanzelf vanaf je telefoon binnen, zonder dat je de telefoonapp hoeft te openen. Tot de eerste to-do’s binnenkomen, staat er **Bijwerken…** op je horloge.
4. Optioneel: voeg de tegel **To-do toevoegen**, de tegel **Praten**, de tegel **To-do's**, de complicatie **To-do's** op je wijzerplaat en de tegel **The Machine** toe (de kleine Machine hieronder).

## Met je stem een to-do toevoegen

**To-do toevoegen** is de eerste knop op het hoofdscherm van je horloge en heeft een eigen tegel. Druk erop en zeg wat er moet gebeuren. Het horloge luistert meteen. Zodra je stopt met praten, voegt je Machine het als to-do toe, net zoals **Nieuwe to-do** in de app. **Toegevoegd** toont de titel. Een paar minuten lang kun je de to-do met **Ongedaan maken** verwijderen alsof je hem nooit had toegevoegd. Druk op **Toetsenbord** als je liever typt. De eerste keer vraagt het horloge om toegang tot de microfoon.

Als je telefoon niet in de buurt is, bewaart het horloge de to-do. Zodra je telefoon weer in de buurt is, stuurt het horloge de to-do naar je Machine.

## Direct antwoord

Stel The Machine in als de app voor je digitale assistent op je horloge, houd de knop lang ingedrukt en stel je vraag. Een paar veelgestelde vragen worden in ongeveer een seconde beantwoord, op basis van de to-do’s en meetings die al op je horloge staan. Daarvoor is geen AI-aanroep nodig:

- ‘Wat staat er op mijn lijst?’: het aantal to-do’s in **Voor jou** en de eerste drie.
- ‘Wat moet ik hierna doen?’: de bovenste to-do in **Voor jou**.
- ‘Is er iets dringends?’: to-do’s met een deadline vandaag of een verstreken deadline.
- ‘Wanneer is mijn volgende meeting?’: de volgende meeting in de komende 24 uur en het tijdstip.
- ‘Voeg … toe aan mijn lijst’ of ‘Herinner me eraan om …’: voegt een to-do toe, net als **To-do toevoegen**.

Het horloge herkent deze vragen in de taal die erop is ingesteld. Tik op een to-do in het antwoord om die te openen, of tik op **Praten** om verder te gaan. Als je iets anders vraagt, start **Praten** meteen. Stel je vraag daar opnieuw. Als je deze vragen via **To-do toevoegen** stelt, krijg je het antwoord in plaats van dat er een to-do wordt aangemaakt.

## Live praten vanaf je pols

Tik op **Praten** op het hoofdscherm of op de tegel **Praten**, of stel de digitale assistent met lang indrukken een andere vraag om de volledige zijbalk voor Praten te starten. Die loopt **Voor jou** één voor één door, leest concepten voor en past ze aan, snoozet en markeert to-do’s als gedaan, voegt to-do’s toe, zoekt personen, projecten, meetings en beloftes op, onthoudt eerdere gesprekken en ondersteunt ‘doe het’ en ‘een bug melden’. Bekijk [Live praten](talk-live.md#on-your-watch).

Als een andere app The Machine opent, wacht Praten totdat je op **Praten** tikt.

Open een to-do op je horloge en tik op **Praten** om alleen over die to-do te praten (maximaal 10 minuten; Praten in de zijbalk duurt maximaal 30 minuten en toont in de laatste minuut een aftelling).

De audio wordt opgenomen met de microfoon en luidspreker van je horloge, of met verbonden Bluetooth-oordopjes als die beschikbaar zijn, en wordt gestreamd via je gekoppelde Android-telefoon. Praat erdoorheen om te onderbreken. De microfoon van je horloge is alleen ingeschakeld als **Live** actief is en het geluid niet gedempt is. Audio wordt nooit opgeslagen. Praten blijft actief als doorlopende activiteit, ook wanneer het scherm uitstaat. Als je afscheid neemt, wordt het gesprek beëindigd.

Als de verbinding met je telefoon even wegvalt, toont het horloge **Opnieuw verbinden…** en pakt het hetzelfde gesprek weer op. Als Praten al op je computer is geopend, biedt het horloge **Beëindigen en hier starten** aan.

Versturen met je stem volgt dezelfde regels als op je Machine: het volledige concept wordt voorgelezen (ontvangers, Cc, Bcc, onderwerp, bestanden en tekst), alleen een duidelijk ja verstuurt het bericht, **Ongedaan maken** telt af op het scherm en via je stem, en concepten die te lang zijn wachten tot je je telefoonscherm of computerscherm gebruikt.

Concepten worden niet op het horloge getoond of als gelezen gemarkeerd. Je kunt ze zelf op je telefoon of computer lezen.

## To-do’s om je pols

Voeg de complicatie **To-do's** toe aan je wijzerplaat om te zien hoeveel to-do’s er in **Voor jou** staan. Het is hetzelfde aantal als in **Voor jou** in de app. Tik erop om de horloge-app te openen. De tegel **To-do's** toont de titels van de bovenste 3 to-do’s. De horloge-app toont alles in **Voor jou**, in dezelfde volgorde als in de app. Vragen vanuit je Fleet en to-do’s na de eerste 100 blijven op je telefoon. Onderaan de lijst staat hoeveel het er zijn.

Tik op een to-do om de titel, samenvatting van één regel en deadline te lezen (‘Deadline morgen’, ‘Deadline do’) en tik daarna op **Praten**, **Als gedaan markeren** of **Snoozen**. Er is geen knop om rechtstreeks te versturen op het horloge. Versturen kan alleen via het voorlezen en bevestigen in Praten, of op je telefoon of computer.

Om de batterij te sparen, vraagt het horloge niet volgens een timer om updates. Je telefoon stuurt nieuwe to-do’s zodra je Machine een update verstuurt, na een actie en elke 15 minuten zolang er een horloge is gekoppeld, zelfs als de telefoonapp gesloten is. Als je de horloge-app, tegel of complicatie opent terwijl de to-do’s ouder zijn dan dat, vraagt het horloge je telefoon om nieuwe op te halen.

## De kleine Machine

Voeg de tegel **The Machine** toe om de robot van je Machine om je pols te zien. Het ledgezicht laat zien hoe het gaat: kalm met een aantal van wat je aandacht nodig heeft, bezig terwijl hij to-do’s klaarmaakt waarvoor je op **Doe het** hebt gedrukt, blij als alles is gedaan en slapend als je op je telefoon bent uitgelogd of je telefoon nog niet heeft geantwoord. Tik erop om de horloge-app te openen.

Als hij in slaap valt omdat je telefoon niet antwoordde, probeert hij het vanzelf opnieuw en wordt hij wakker zodra je telefoon reageert. Je hoeft de app niet te openen.

Op andere wijzerplaten heet onze complicatie **To-do's**. Die toont het aantal dingen dat je aandacht nodig heeft en werkt op elke wijzerplaat.

### De wijzerplaat van The Machine

Op Wear OS 6 heeft de horloge-app een eigen wijzerplaat. Die verschijnt in de lijst met wijzerplaten zodra de app is geïnstalleerd, maar je wijzerplaat verandert niet totdat je die zelf kiest. Druk onderaan in de horloge-app op **Wijzerplaat van The Machine gebruiken**, of houd je wijzerplaat ingedrukt en kies **The Machine**. Wear OS vraagt één keer of de app je wijzerplaat mag wijzigen. Als je nee hebt gezegd, kies je de wijzerplaat zelf uit de lijst.

De knop wordt alleen getoond zolang dit nog niet je wijzerplaat is.

De wijzerplaat toont de tijd en datum, de kleine Machine in het midden met een badge voor wat je aandacht nodig heeft en onderaan de batterij. The Machine is onderdeel van de wijzerplaat, geen complicatie die je kunt vervangen. Tik erop om de horloge-app te openen. The Machine zwaait als je je pols optilt, wordt druk terwijl hij to-do’s klaarmaakt en juicht als alles is gedaan. Na ongeveer 15 seconden rust hij uit om batterij te sparen.

Je kiest zelf wat er in de twee ringen aan de zijkanten staat. Ze beginnen met het weer (of het aantal stappen als er geen weergegevens zijn) en je hartslag. Houd de wijzerplaat ingedrukt en druk op **Aanpassen** om de ringen te wijzigen. Tik op een ring om de bijbehorende app te openen. De hartslagring opent de hartslagapp van je horloge.

Op een scherm dat altijd aan staat, wordt de wijzerplaat grijs en gedimd: zonder gloed, kleur of beweging. De kleine Machine behoudt zijn stemming: kalm met zijn aantal, aan het denken, juichend of slapend. De tijd, batterij, ringen en het aantal to-do’s blijven bijgewerkt.

## Meetingnotities opnemen

Tik op **Meeting opnemen** op je horloge of op de tegel **Praten**. Er verschijnt een herinnering om de mensen in de meeting te vertellen dat de opname aanstaat. De opname begint pas als je op **Opname starten** drukt.

Tijdens de opname toont het horloge een live timer, de knoppen **Pauzeren** en **Stoppen**, en een indicator voor de lopende opname op de wijzerplaat. Je kunt maximaal 2 uur opnemen. Met **Pauzeren** wordt de microfoon uitgeschakeld en stopt de timer. Met **Hervatten** ga je verder met dezelfde opname.

Is de batterij van je horloge leeggeraakt, is het opnieuw opgestart of is het tussendoor bijgewerkt? De notities worden gemaakt op basis van wat er tot dan toe is opgenomen (maximaal het laatste halve minuutje), zodra je horloge weer aanstaat en in de buurt van je telefoon is. Open The Machine op je horloge om de opname meteen te versturen.

De audio wordt in fragmenten van 30 seconden naar je telefoon gestreamd. Je Machine transcribeert de opname zoals bij [spraak invoeren](voice-input.md), koppelt die aan de meeting in je agenda waarmee de opname overlapt en maakt meetingnotities en vervolg-to-do’s. Als er meerdere meetings overlappen, krijgt een meeting met andere mensen voorrang op een meeting waarin je alleen bent. Een meeting met een Zoom-, Meet- of Teams-link krijgt voorrang op een meeting zonder link. Als er niet één duidelijke meeting is, worden de notities als eigen notities opgeslagen.

Zodra de notities klaar zijn, tonen je telefoon en horloge **Notities klaar**. Er wordt een to-do gemaakt met de titel **Notities van je opname om 14:02** (of **Notities van** gevolgd door de naam van de meeting), met de volledige samenvatting. Met **Notities lezen** open je de notities. Een vervolgstap waar niemand anders aan werkt, wordt aan jou toegewezen.

De audio wordt meteen van je horloge en telefoon verwijderd zodra je Machine bevestigt dat hij elk fragment heeft ontvangen. Er wordt niets naar derden gestuurd, behalve naar de AI-provider die op je Machine is ingesteld.

## De hele dag luisteren

Dit is een experiment dat uitstaat, tenzij je het zelf inschakelt met `"wear_listen_all_day": true` in de `config.json` van je Machine. Het is nergens anders beschikbaar. Daarna staat **De hele dag luisteren** op het hoofdscherm van je horloge.

Als het horloge luistert, staat **De hele dag luisteren** bovenaan het hoofdscherm, met een rode stip. Op de wijzerplaat staat het pictogram voor een lopende activiteit. Tik één keer om het luisteren te pauzeren en de microfoon uit te schakelen. Met **Stoppen met luisteren** beëindig je het luisteren.

Het horloge bewaart alleen stemmen: geluid met de toonhoogte van iemand die praat, die beweegt zoals een stem dat doet. Elk spraakfragment, dat eindigt na een minuut stilte of na 10 minuten, wordt naar je Machine gestuurd. Een fragment tijdens een meeting in je agenda wordt toegevoegd aan de notities van die meeting.

De rest wordt stilletjes als gesprekken bewaard: fragmenten die een paar minuten of minder uit elkaar liggen, worden samengevoegd tot één gesprek met één transcriptie en één set notities. Ze worden gebruikt voor zoeken, je Graph en je geheugen, net als je andere bronnen, maar maken geen to-do ‘Notities van je opname’ aan. Alleen een echte vervolgactie wordt een to-do, zoals iets wat je hebt beloofd of iemand je heeft gevraagd, met het gesprek als bron.

Stilte, geluiden zoals geritsel, voetstappen of verkeer, een gelijkmatig gezoem zoals van een ventilator of koelkast en korte geluiden verlaten het horloge nooit. Ook een fragment met maar weinig stemgeluid wordt niet verstuurd, net als muziek met nauwelijks pauzes, zoals veel popmuziek. Gesprekken op een tv of met zacht spelende muziek op de achtergrond worden bewaard. Gesprekken boven muziek die bijna even luid is, worden misschien niet bewaard. De audio van elk fragment wordt van het horloge en de telefoon verwijderd zodra je Machine het heeft ontvangen.

Na een app-update, een herstart van het horloge of als het horloge het luisteren stopt om geheugen te besparen, staat Android niet toe dat een app de microfoon zelf weer inschakelt. Op de wijzerplaat en in meldingen toont het horloge dan **Luisteren gestopt na een update** (of na een herstart). Tik één keer om weer te luisteren. Als je het luisteren hebt gepauzeerd of gestopt, blijft dat zo en wordt er niets getoond.

Een ingeschakelde microfoon kost batterij. Daarom neemt het horloge bij stilte alleen af en toe geluid op: een halve seconde luisteren per 5 seconden, met de microfoon uit en het horloge tussendoor in slaapstand. Zodra het iets hoort dat een stem kan zijn, blijft de microfoon aan totdat het spraakfragment eindigt. Daarom mis je meestal de eerste 2 of 3 seconden van een gesprek, en soms wel 5 seconden. Korte opmerkingen werden sowieso nooit bewaard.

De microfoon schakelt ook vanzelf uit als je het horloge afdoet, de bedtijdmodus inschakelt of de theatermodus inschakelt. Op het hoofdscherm staat dan **Niet om de pols: microfoon uit** of **Bedtijd: microfoon uit**. Zodra je het horloge weer omdoet, gaat het luisteren vanzelf verder. Niet elk horloge laat apps weten wanneer je het afdoet.

Om minder gegevens te versturen, comprimeert het horloge de audio tot ongeveer een tiende van de oorspronkelijke grootte (met een bijgewerkte telefoonapp). Het verstuurt de audio vervolgens in batches om de paar minuten in plaats van elke 30 seconden, of meteen als het horloge wordt opgeladen. Daardoor komen de notities een paar minuten later.

Een tweede experiment bovenop het eerste, `"listen_richer_notes": true`, maakt de notities uitgebreider. Een fragment wordt alleen gekoppeld aan een meeting waaraan je deelneemt, nooit aan een meeting die je hebt afgewezen, een meeting van een collega op een gedeelde agenda waar jij niet in staat, of een focusblok. Als die meeting een eigen transcriptie heeft van Google Meet, Zoom of een andere meetingapp, worden de notities op basis daarvan gemaakt zodra de meeting is afgelopen.

Als dit experiment aanstaat, krijgt een gesprek buiten een meeting een korte titel die zegt waar het over ging, in plaats van ‘Gesprek’.

Een derde experiment, `"listen_voice_labels": true`, geeft aan wie wat heeft gezegd. Je Machine maakt zelf onderscheid tussen sprekers: jouw beurten worden aangeduid met ‘Jij’, andere sprekers met ‘Spreker 2’, ‘Spreker 3’ enzovoort. In de notities wordt elke belofte toegewezen aan degene die die heeft gedaan. Als de gasten van de meeting of een hardop uitgesproken naam duidelijk maken om wie het gaat, gebruiken de notities die naam.

Je Machine leert je stem alleen van je eigen spraakinvoer. Gebruik die eerst ongeveer een minuut in totaal. Wat je Machine heeft geleerd, blijft op je Machine staan. Met **Instellingen**, **Algemeen**, **Je stem** en **Verwijderen** wis je die informatie. Andere sprekers worden alleen bewaard zolang een fragment wordt verwerkt en nooit opgeslagen. Hiervoor verlaat geen audio je Machine. De labels kunnen af en toe niet kloppen, vooral bij korte opmerkingen.

Onder **Stoppen met luisteren** toont het horloge het batterijverbruik per uur zodra er 15 minuten zijn verstreken. Daarna toont het het batterijniveau toen het luisteren begon en het huidige niveau. Tijd aan de oplader telt niet mee. De meting begint opnieuw zodra je het horloge van de oplader haalt. Nadat je het luisteren stopt, blijft de laatste meting staan. Vertel de mensen om je heen wanneer het horloge luistert.

## Als je telefoon niet in de buurt is

Als je telefoon niet in de buurt is, toont het horloge **Telefoon niet verbonden**. Voor live **Praten** is je telefoon nodig. Praten start pas weer zodra de verbinding is hersteld. Acties zoals **To-do toevoegen**, **Als gedaan markeren**, **Snoozen** en opgenomen meetingfragmenten blijven privé op het horloge in de wachtrij staan en worden automatisch verstuurd zodra je telefoon weer verbinding maakt. Als je Machine niet bereikbaar is, blijven ze in de wachtrij staan en wordt het opnieuw geprobeerd.

Een opname die nog moet worden verstuurd, wordt nooit vanzelf verwijderd. **Meeting opnemen** toont de opname met de opties **Nu versturen** en **Weggooien**.

Alles wat in de wachtrij staat, hoort bij de Machine waarop je telefoon was ingelogd toen je het maakte. Als je telefoon nu bij een andere Machine is ingelogd, verwijdert het horloge de opname en laat het dat weten, in plaats van die naar die Machine te sturen.
