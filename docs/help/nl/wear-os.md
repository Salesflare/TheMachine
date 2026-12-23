---
title: Wear OS-watchapp
area: getting-started
summary: Voeg to-do's met je stem toe, krijg direct antwoord, praat met The Machine, neem meetingnotities op en luister de hele dag (experimenteel) met een Wear OS-horloge.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: b275977e07c3c42d
---
De Wear OS-app wordt samen met [The Machine voor Android](mobile-app.md) aangeboden in Google Play (Wear OS 4 en hoger). De app gebruikt de bestaande login van je gekoppelde Android-telefoon. Je hoeft het horloge niet apart te koppelen of erop in te loggen.

Je Machine bewaart geen adres, cookies of inloggegevens op het horloge. Elk verzoek gaat via de Wearable Data Layer van Google van het horloge naar de telefoonapp. De telefoon maakt vervolgens verbinding met je Machine.

## Instellen

1. Installeer The Machine vanuit Google Play op je Android-telefoon en log in.
2. Open Google Play op je Wear OS-horloge en installeer The Machine onder Apps op je telefoon.
3. Je to-do's komen vanzelf vanaf je telefoon binnen, zonder dat je de telefoonapp hoeft te openen. Tot de eerste to-do's binnenkomen, toont het horloge **Bijwerken…**.
4. Optioneel: voeg de tegel **Een to-do toevoegen**, de tegel **Praten**, de tegel **To-do's**, de complicatie **To-do's** op je wijzerplaat en de tegel **The Machine** toe (de kleine Machine, hieronder).

## Een to-do met je stem toevoegen

**Een to-do toevoegen** is de eerste knop op het hoofdscherm van het horloge en heeft een eigen tegel. Druk erop en zeg wat er moet gebeuren. Het horloge luistert meteen. Zodra je stopt met praten, voegt je Machine het toe als to-do, net als **Nieuwe to-do** in de app. **Toegevoegd** toont de titel. Je kunt het een paar minuten lang met **Ongedaan maken** verwijderen, alsof je het nooit hebt toegevoegd. Wil je liever typen? Druk dan op **Toetsenbord**. De eerste keer vraagt het horloge om toegang tot de microfoon.

Als je telefoon niet in de buurt is, bewaart het horloge de to-do. Zodra je telefoon weer in de buurt is, stuurt het horloge de to-do naar je Machine.

## Direct antwoord

Stel The Machine in als de digitale assistentapp van je horloge en houd de knop voor de assistent ingedrukt om iets te vragen. Op een paar veelgestelde vragen krijg je binnen ongeveer een seconde antwoord. Dat antwoord komt van de to-do's en meetings die al op je horloge staan, zonder AI-aanroep:

- ‘Wat staat er op mijn lijst?’: het aantal to-do's in **Voor jou** en de eerste drie.
- ‘Wat komt hierna?’: de eerste to-do in **Voor jou**.
- ‘Is er iets dringends?’: to-do's met een deadline vandaag of een verstreken deadline.
- ‘Wanneer is mijn volgende meeting?’: de volgende meeting binnen 24 uur en het tijdstip.
- ‘Voeg … toe aan mijn lijst’ of ‘Herinner me eraan om …’: voegt een to-do toe, net als **Een to-do toevoegen**.

Het horloge herkent deze vragen in de taal die het zelf gebruikt. Tik op een to-do in het antwoord om die te openen, of tik op **Praten** om verder te gaan. Met elke andere vraag start **Praten** meteen, zodat je de vraag daar opnieuw kunt stellen. Als je dezelfde vragen stelt via **Een to-do toevoegen**, krijg je antwoord in plaats van dat er een to-do van wordt gemaakt.

## Live praten vanaf je pols

Tik op **Praten** op het hoofdscherm of op de tegel **Praten**, of stel de assistent die je opent door de knop ingedrukt te houden een andere vraag. Zo start je het volledige gesprek in de zijbalk. Het doorloopt **Voor jou** stap voor stap, leest concepten voor en past ze aan, snoozet to-do's, markeert ze als gedaan, voegt to-do's toe, zoekt personen, projecten, meetings en beloftes op, onthoudt eerdere gesprekken en ondersteunt ‘doe het’ en ‘meld een bug’. Lees meer in [Live praten](talk-live.md#on-your-watch).

Als een andere app The Machine opent, wacht Praten tot je op **Praten** tikt.

Open een to-do op het horloge en tik op **Praten** om alleen over die to-do te praten (maximaal 10 minuten; Praten in de zijbalk duurt maximaal 30 minuten en toont een aftelling in de laatste minuut).

De audio gebruikt de microfoon en luidspreker van het horloge, of indien beschikbaar verbonden Bluetooth-oordopjes. De audio wordt via je gekoppelde Android-telefoon gestreamd. Praat erdoorheen om te onderbreken. De microfoon van het horloge staat alleen aan als **Live** actief is en het geluid niet gedempt is. Audio wordt nooit opgeslagen. Een actieve activiteit houdt Praten gaande als het scherm uitstaat. Als je afscheid neemt, wordt het gesprek beëindigd.

Als de verbinding met je telefoon even wegvalt, toont het horloge **Opnieuw verbinden…** en hervat het hetzelfde gesprek. Als Praten al op je computer is geopend, biedt het horloge **Daar stoppen en hier starten**.

Voor versturen met je stem gelden dezelfde regels als op je Machine: het volledige concept wordt hardop voorgelezen (ontvangers, Cc, Bcc, onderwerp, bestanden en tekst), alleen een duidelijk ‘ja’ verstuurt het, **Ongedaan maken** telt af op het horlogescherm en via je stem, en te lange concepten wachten tot je het scherm van je telefoon of computer gebruikt.

Het horloge toont geen concepten en markeert ze niet als gelezen. Je kunt concepten zelf lezen op je telefoon of computer.

## To-do's om je pols

Voeg de complicatie **To-do's** toe aan je wijzerplaat om te zien hoeveel to-do's er in **Voor jou** staan. Dat is hetzelfde aantal als bij **Voor jou** in de app. Tik erop om de horlogeapp te openen. De tegel **To-do's** toont de eerste drie titels. De horlogeapp toont alle to-do's uit **Voor jou**, in dezelfde volgorde als in de app. Vragen vanuit je Fleet en to-do's na de eerste 100 blijven op je telefoon. Onderaan de lijst staat hoeveel het er zijn.

Tik op een to-do om de titel, samenvatting van één regel en deadline te lezen (‘Morgen deadline’, ‘Deadline do’) en tik daarna op **Praten**, **Als gedaan markeren** of **Snoozen**. Er is geen knop om rechtstreeks vanaf het horloge te versturen. Versturen kan alleen via het voorlezen en bevestigen in Praten, of vanaf je telefoon of computer.

Om de batterij te sparen, controleert het horloge niet volgens een timer op updates. Je telefoon stuurt nieuwe to-do's door als je Machine een update verstuurt, na een actie en elke 15 minuten zolang er een horloge is gekoppeld, zelfs als de telefoonapp is gesloten. Als je de horlogeapp, tegel of complicatie opent terwijl de to-do's ouder zijn dan dat, vraagt het horloge je telefoon om nieuwe to-do's.

## De kleine Machine

Voeg de tegel **The Machine** toe om de robot van je Machine om je pols te zien. Het ledgezicht laat zien hoe het gaat: rustig met een teller van wat je aandacht nodig heeft, af en toe denkend terwijl hij aan **Doe het** werkt, blij als alles gedaan is en slapend als je op je telefoon bent uitgelogd of je telefoon nog niet heeft geantwoord. Tik erop om de horlogeapp te openen.

Als hij in slaap valt omdat je telefoon niet heeft geantwoord, probeert hij het vanzelf opnieuw en wordt hij wakker zodra je telefoon antwoordt. Je hoeft de app niet te openen.

Op andere wijzerplaten heet onze complicatie **To-do's**. Die toont het aantal dingen dat je aandacht nodig heeft en werkt op elke wijzerplaat.

### De wijzerplaat van The Machine

Op Wear OS 6 heeft de horlogeapp een eigen wijzerplaat. Die verschijnt in de lijst met wijzerplaten zodra de app is geïnstalleerd. Je huidige wijzerplaat verandert niet, tenzij je daar zelf voor kiest. Druk onderaan in de horlogeapp op **De wijzerplaat van The Machine gebruiken** of houd je wijzerplaat ingedrukt en kies **The Machine**. Wear OS vraagt één keer of de app je wijzerplaat mag wijzigen. Als je nee hebt gekozen, selecteer je de wijzerplaat in de lijst.

De knop wordt alleen getoond zolang deze wijzerplaat nog niet is ingesteld.

De wijzerplaat toont de tijd en datum, de kleine Machine in het midden met een badge voor wat je aandacht nodig heeft en je batterij onderaan. The Machine maakt deel uit van de wijzerplaat en is geen verwisselbare complicatie. Tik erop om de horlogeapp te openen. Als alles gedaan is, viert hij dat en gaat hij daarna rusten om batterij te sparen.

Zolang iets je aandacht nodig heeft, laat The Machine telkens als je op je horloge kijkt ongeveer drie seconden iets anders zien: zwaaien, rondkijken, rekken of lezen. 's Ochtends drinkt hij koffie, laat op de avond gaapt hij en in het weekend luistert hij naar muziek of geeft hij een plant water. Als er nog één of twee to-do's zijn, wiegt hij heen en weer. Af en toe is er een verrassing.

Terwijl je Machine aan **Doe het** werkt, toont ongeveer één op de drie of vier blikken hem aan het werk: typen, denken of de krant lezen. De teller blijft staan. De animatie stopt als het werk klaar is, of na 10 minuten als het langer duurt.

Je kunt zelf kiezen wat de twee ringen aan de zijkanten tonen. Ze beginnen met het weer (of je stappen als er geen weergegevens zijn) en je hartslag. Houd de wijzerplaat ingedrukt en tik op **Aanpassen** om ze te wijzigen. Tik op een ring om de bijbehorende app te openen. De hartslagring opent de hartslagapp van je horloge.

Op een scherm dat altijd aan staat, wordt de wijzerplaat grijs en gedimd: geen gloed, kleur of beweging. De kleine Machine blijft in zijn huidige stemming: hij houdt stil in een van zijn houdingen met de teller erbij, juicht of slaapt. De tijd, batterij, ringen en het aantal to-do's blijven bijgewerkt.

## Meetingnotities opnemen

Tik op **Meeting opnemen** op het horloge of op de tegel **Praten**. Op het scherm verschijnt een herinnering om de mensen in de meeting te laten weten dat er wordt opgenomen. De opname begint pas als je op **Opname starten** drukt.

Tijdens de opname toont het horloge een timer die live wordt bijgewerkt, de knoppen **Pauzeren** en **Stoppen** en een indicator op de wijzerplaat. Opnemen kan maximaal 2 uur. Met **Pauzeren** zet je de microfoon uit en stopt de timer. Met **Hervatten** ga je verder met dezelfde opname.

Is de batterij van het horloge halverwege leeg, wordt het opnieuw opgestart of bijgewerkt? Dan worden de notities gemaakt op basis van wat tot dat moment is opgenomen (maximaal de laatste halve minuut). Dat gebeurt zodra het horloge weer aan staat en in de buurt van je telefoon is. Open The Machine op het horloge om de opname meteen te versturen.

De audio wordt in fragmenten van 30 seconden naar je telefoon gestreamd. Je Machine zet de audio om in tekst, net als bij [spraak invoeren](voice-input.md), koppelt die aan de meeting in je agenda waarmee de opname overlapt en maakt meetingnotities en opvolgto-do's. Als er meerdere meetings overlappen, krijgt een meeting met andere mensen voorrang op een meeting waar je alleen bent. Een meeting met een Zoom-, Meet- of Teams-link krijgt voorrang op een meeting zonder link. Als er geen duidelijke meeting is, worden de notities als je eigen notities opgeslagen.

Als de notities klaar zijn, tonen je telefoon en horloge **Notities klaar**. Er wordt een to-do met de naam **Notities van je opname van 14:02** (of **Notities van** gevolgd door de naam van de meeting) gemaakt, met de volledige samenvatting. Met **Notities lezen** open je de notities. Een actiepunt waar niemand anders aan werkt, wordt aan jou toegewezen.

De audio wordt van het horloge en de telefoon verwijderd zodra je Machine bevestigt dat hij elk fragment heeft ontvangen. Er wordt niets verstuurd naar derden, behalve naar de AI-provider die op je Machine is ingesteld.

## De hele dag luisteren

Dit is een experiment dat standaard uitstaat. Je kunt het zelf inschakelen met `"wear_listen_all_day": true` in de `config.json` van je Machine. Deze functie is nergens anders beschikbaar. Daarna toont het hoofdscherm van het horloge **De hele dag luisteren**.

Als het horloge luistert, staat **De hele dag luisteren** bovenaan het hoofdscherm, met een rode stip. Ook toont de wijzerplaat het pictogram voor een actieve opname. Met één tik pauzeer je de functie en zet je de microfoon uit. Met **Stoppen met luisteren** beëindig je de functie.

Het horloge houdt alleen stemmen bij: geluid met de toonhoogte van iemand die praat en een toonhoogte die beweegt zoals een stem. Elk spraakfragment wordt naar je Machine gestuurd zodra er een minuut stilte is geweest of na 10 minuten. Een fragment tijdens een meeting in je agenda wordt aan de notities van die meeting toegevoegd.

De rest wordt stilletjes bewaard als gesprekken. Fragmenten met hooguit een paar minuten ertussen worden samengevoegd tot één gesprek, met één transcript en één set notities. Ze kunnen worden doorzocht en worden toegevoegd aan je Graph en geheugen, net als je andere bronnen. Er wordt geen to-do ‘Notities van je opname’ van gemaakt. Alleen een echte opvolgactie wordt een to-do, bijvoorbeeld iets wat je hebt beloofd of wat iemand je heeft gevraagd. Het gesprek wordt daarbij als bron gebruikt.

Stilte, geluid zoals geritsel, voetstappen of verkeer, een aanhoudend gezoem zoals van een ventilator of koelkast en korte geluiden verlaten het horloge nooit. Dat geldt ook voor fragmenten met maar een beetje stemgeluid en voor muziek met nauwelijks pauzes, zoals veel popmuziek. Gesprekken op een tv of met zacht afgespeelde muziek op de achtergrond worden bewaard. Gesprekken boven muziek die bijna even hard staat, worden soms niet bewaard. De audio van elk fragment wordt van het horloge en de telefoon verwijderd zodra je Machine die heeft ontvangen.

Na een app-update, een herstart van het horloge of als het horloge de functie stopt om geheugen te besparen, kan Android een app de microfoon niet vanzelf weer laten inschakelen. Op de wijzerplaat en in meldingen toont het horloge dan **Luisteren gestopt na een update** (of na een herstart). Met één tik start je het luisteren opnieuw. Als je het zelf hebt gepauzeerd of gestopt, blijft dat zo en wordt er niets getoond.

Een open microfoon verbruikt batterij. Daarom neemt het horloge bij stilte alleen korte samples: elke 5 seconden luistert het een halve seconde, met de microfoon uit en het horloge in slaapstand tussendoor. Zodra het iets hoort dat een stem kan zijn, blijft de microfoon aan tot het spraakfragment eindigt. Daardoor mis je meestal de eerste 2 of 3 seconden van een gesprek en soms tot ongeveer 5 seconden. Korte opmerkingen werden toch al niet bewaard.

De microfoon schakelt ook vanzelf uit als je het horloge afdoet, de bedtijdmodus inschakelt of de theatermodus gebruikt. Het hoofdscherm toont dan **Niet om je pols: microfoon uit** of **Bedtijd: microfoon uit**. Zodra je het horloge weer omdoet, gaat het luisteren vanzelf verder. Niet elk horloge laat apps weten wanneer je het afdoet.

Om minder data te versturen, comprimeert het horloge de audio tot ongeveer een tiende van de oorspronkelijke grootte (met een bijgewerkte telefoonapp). Vervolgens stuurt het de audio in batches om de paar minuten, in plaats van elke 30 seconden. Tijdens het opladen verstuurt het horloge de audio meteen. Daardoor zijn de notities een paar minuten later beschikbaar.

Een tweede experiment, `"listen_richer_notes": true`, maakt de notities uitgebreider. Een fragment wordt alleen aan een meeting toegevoegd waar je zelf aan deelneemt, nooit aan een meeting die je hebt geweigerd, aan een meeting van een collega op een gedeelde agenda waar jij niet bij hoort of aan een focusblok. Heeft de meeting een eigen transcript van Google Meet, Zoom of een andere meetingapp? Dan worden de notities na afloop van de meeting op basis van dat transcript gemaakt.

Als je deze functie inschakelt, krijgt een gesprek buiten een meeting een korte titel die beschrijft waar het over ging, in plaats van ‘Gesprek’.

Een derde experiment, `"listen_voice_labels": true`, geeft aan wie wat heeft gezegd. Je Machine herkent zelf wie er aan het woord is. Jouw bijdragen worden aangeduid als ‘Jij’, die van anderen als ‘Spreker 2’, ‘Spreker 3’ enzovoort. De notities koppelen elke belofte aan degene die die heeft gedaan. Als de deelnemers aan de meeting of een hardop genoemde naam duidelijk maken wie iemand is, gebruiken de notities die naam.

Je Machine leert jouw stem alleen van je eigen spraakopnamen. Gebruik daarvoor eerst in totaal ongeveer een minuut aan spraakopnamen. Wat je Machine leert, blijft op je Machine. Met **Instellingen**, **Algemeen**, **Je stem**, **Verwijderen** verwijder je deze gegevens. De stemmen van anderen worden alleen bijgehouden zolang een fragment wordt verwerkt en worden nooit opgeslagen. Hiervoor verlaat er geen audio je Machine. De sprekerlabels kunnen soms onjuist zijn, vooral bij korte opmerkingen.

Onder **Stoppen met luisteren** toont het horloge het batterijverbruik per uur zodra er 15 minuten zijn verstreken. Daarna toont het de batterijstand bij het begin van het luisteren en nu. De tijd aan de oplader telt niet mee. De meting begint opnieuw zodra je het horloge van de oplader haalt. Nadat je stopt, blijft de laatste meting staan. Laat de mensen om je heen weten wanneer de functie aanstaat.

## Als je telefoon niet in de buurt is

Als je telefoon niet in de buurt is, toont het horloge **Telefoon niet verbonden**. Voor live **Praten** is je telefoon nodig. Praten start pas weer als de verbinding is hersteld. Acties zoals **Een to-do toevoegen**, **Als gedaan markeren**, **Snoozen** en opgenomen meetingfragmenten blijven privé in de wachtrij op het horloge staan. Ze worden automatisch verstuurd zodra je telefoon weer verbinding maakt. Als je Machine niet bereikbaar is, blijven ze in de wachtrij en wordt het opnieuw geprobeerd.

Een opname die klaarstaat om te versturen, wordt nooit vanzelf verwijderd. In **Meeting opnemen** zie je de opname met **Nu versturen** en **Weggooien**.

Alles in de wachtrij hoort bij de Machine waarop je telefoon was ingelogd toen je het maakte. Als je telefoon nu bij een andere Machine is ingelogd, verwijdert het horloge het item en laat het dat weten, in plaats van het naar die Machine te versturen.
