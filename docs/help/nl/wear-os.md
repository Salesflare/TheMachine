---
title: Wear OS-watchapp
area: getting-started
summary: Voeg met je stem to-do’s toe, krijg direct antwoord, praat met The Machine, neem meetingnotities op en luister de hele dag (een experiment) vanaf een Wear OS-horloge.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 492895e17cb5d218
---
De Wear OS-app wordt meegeleverd met [The Machine voor Android](mobile-app.md) op Google Play (Wear OS 4 en hoger). De app werkt via de bestaande login van je gekoppelde Android-telefoon. Je hoeft je horloge niet apart te koppelen of erop in te loggen.

Op het horloge worden nooit het adres, de cookies of de inloggegevens van je Machine opgeslagen. Elk verzoek gaat via Google's Wearable Data Layer van het horloge naar de telefoonapp. De telefoon communiceert met je Machine.

## Instellen

1. Installeer The Machine op je Android-telefoon via Google Play en log in.
2. Open Google Play op je Wear OS-horloge en installeer The Machine onder Apps op je telefoon.
3. Je to-do's worden automatisch vanaf je telefoon gesynchroniseerd, zonder dat je de telefoonapp hoeft te openen. Tot de eerste to-do's binnenkomen, staat er **Bijwerken…** op het horloge.
4. Optioneel: voeg de tegel **To-do toevoegen**, de tegel **Praten**, de tegel **To-do's** en de complicatie **To-do's** aan je wijzerplaat toe.

## Een to-do toevoegen met je stem

**To-do toevoegen** is de eerste knop op het hoofdscherm van je horloge en heeft ook een eigen tegel. Druk erop en zeg wat je moet doen. Het horloge luistert meteen. Als je stopt met praten, voegt je Machine het toe als to-do, net als met **Nieuwe to-do** in de app. **Toegevoegd** laat de titel zien. Je kunt de to-do een paar minuten lang verwijderen met **Ongedaan maken**, alsof je hem nooit hebt toegevoegd. Wil je liever typen? Druk dan op **Toetsenbord**. De eerste keer vraagt het horloge om toegang tot de microfoon.

Als je telefoon niet in de buurt is, bewaart het horloge de to-do. Je Machine ontvangt hem zodra je telefoon weer in de buurt is.

## Direct antwoord

Stel The Machine in als de digitale assistent-app van je horloge, houd de knop lang ingedrukt en stel je vraag. Een aantal veelgestelde vragen wordt in ongeveer een seconde beantwoord op basis van de to-do's en meetings die al op je horloge staan, zonder AI-verzoek:

- ‘Wat staat er op mijn lijst?’: hoeveel to-do's er in **Voor jou** staan en de eerste drie.
- ‘Wat komt hierna?’: de bovenste to-do in **Voor jou**.
- ‘Is er iets dringends?’: to-do's met een deadline vandaag of een verlopen deadline.
- ‘Wanneer is mijn volgende meeting?’: de volgende meeting in de komende 24 uur en het tijdstip.
- ‘Voeg … toe aan mijn lijst’ of ‘Herinner me eraan om …’: voegt een to-do toe, net als **To-do toevoegen**.

Het horloge herkent deze vragen in de taal die op het horloge is ingesteld. Tik op een to-do in het antwoord om die te openen, of tik op **Praten** om verder te gaan. Bij alle andere vragen start **Praten** meteen. Stel je vraag daar opnieuw. Als je dezelfde vragen stelt via **To-do toevoegen**, krijg je het antwoord in plaats van dat er een to-do wordt aangemaakt.

## Live praten vanaf je pols

Tik op **Praten** op het hoofdscherm of op de tegel **Praten**, of stel de assistent die je opent door de knop lang ingedrukt te houden een andere vraag. Zo start je de volledige Talk in de zijbalk. Hij loopt stap voor stap door **Voor jou**, leest concepten voor en past ze aan, snoozet to-do's, markeert ze als gedaan, voegt to-do's toe, zoekt mensen, projecten, meetings en beloftes op, onthoudt eerdere gesprekken en begrijpt ‘doe het’ en ‘meld een bug’. Lees meer over [Live praten](talk-live.md#on-your-watch).

Als een andere app The Machine opent, wacht Talk tot je op **Praten** tikt.

Open een to-do op het horloge en tik op **Praten** om alleen over die to-do te praten (maximaal 10 minuten; Talk in de zijbalk duurt maximaal 30 minuten en toont in de laatste minuut een aftelling).

De audio wordt opgenomen met de microfoon en luidspreker van het horloge, of met verbonden Bluetooth-oortjes als die aanwezig zijn, en wordt via je gekoppelde Android-telefoon gestreamd. Praat om de audio te onderbreken. De microfoon van het horloge staat alleen aan als **Live** actief is en het geluid niet gedempt is. Audio wordt nooit opgeslagen. Een activiteit die bezig is, houdt Talk actief wanneer het scherm uitstaat. Zeg gedag om Talk te beëindigen.

Als de verbinding met je telefoon even wegvalt, toont het horloge **Opnieuw verbinden…** en wordt hetzelfde Talk-gesprek hervat. Als Talk al openstaat op je computer, biedt het horloge de optie **Beëindigen en hier starten**.

Bij versturen met je stem gelden dezelfde regels als op je Machine: het volledige concept wordt hardop voorgelezen (ontvangers, Cc, Bcc, onderwerp, bestanden en tekst), alleen een duidelijk ‘ja’ verstuurt het bericht, **Ongedaan maken** telt af op het horlogescherm en via je stem, en te lange concepten wachten tot je het scherm van je telefoon of computer gebruikt.

Op het horloge worden geen concepten getoond of als gelezen gemarkeerd. Je kunt concepten zelf lezen op je telefoon of computer.

## To-do's om je pols

Voeg de complicatie **To-do's** aan je wijzerplaat toe om te zien hoeveel to-do's er in **Voor jou** staan. Dat is hetzelfde aantal dat **Voor jou** in de app toont. Tik erop om de horlogeapp te openen. De tegel **To-do's** toont de eerste 3 titels. De horlogeapp toont alle to-do's in **Voor jou**, in dezelfde volgorde als in de app. Verzoeken van je Fleet en to-do's na de eerste 100 blijven op je telefoon. Onderaan de lijst staat hoeveel het er zijn.

Tik op een to-do om de titel, een samenvatting van één regel en de deadline te lezen (‘Deadline morgen’, ‘Deadline do’). Tik daarna op **Praten**, **Als gedaan markeren** of **Snoozen**. Op het horloge kun je niet rechtstreeks op een knop voor versturen tikken. Versturen gebeurt alleen via het voorlezen en bevestigen in Talk, of via je telefoon of computer.

Om de batterij te sparen, controleert het horloge niet op vaste tijden op updates. Je telefoon stuurt nieuwe to-do's door wanneer je Machine een update verstuurt, na een actie en elke 15 minuten zolang er een horloge is gekoppeld, ook als de telefoonapp gesloten is. Open je de horlogeapp, tegel of complicatie terwijl de to-do's ouder zijn, dan vraagt het horloge je telefoon om nieuwe op te halen.

## Meetingnotities opnemen

Tik op **Meeting opnemen** op je horloge of op de tegel **Praten**. Op het scherm staat een herinnering om de mensen in de meeting te vertellen dat de opname aanstaat. De opname begint pas als je op **Opname starten** drukt.

Tijdens de opname toont het horloge een timer, de knoppen **Pauzeren** en **Stoppen** en een indicator op de wijzerplaat. Je kunt maximaal 2 uur opnemen. Met **Pauzeren** wordt de microfoon uitgezet en stopt de timer. Met **Hervatten** ga je verder met dezelfde opname.

Is de batterij van het horloge leeg, is het opnieuw gestart of is het bijgewerkt tijdens de opname? De notities worden gemaakt op basis van wat er tot dan toe is opgenomen, tot maximaal het laatste halve minuut. Dat gebeurt zodra het horloge weer aanstaat en in de buurt van je telefoon is. Open The Machine op het horloge om de opname meteen te versturen.

De audio wordt in fragmenten van 30 seconden naar je telefoon gestreamd. Je Machine zet de audio om naar tekst, net als bij [spraakinput](voice-input.md), koppelt die aan de meeting in je agenda die ermee overlapt en maakt meetingnotities en vervolgto-do's. Als er meerdere meetings overlappen, krijgt een meeting met andere mensen voorrang op een meeting waar je alleen aan deelneemt. Een meeting met een Zoom-, Meet- of Teams-link krijgt voorrang op een meeting zonder link. Als er niet één duidelijke meeting is, worden de notities als je eigen notities opgeslagen.

Als de notities klaar zijn, tonen je telefoon en horloge **Notities klaar**. Een to-do met de naam **Notities van je opname om 14:02** (of **Notities van** de naam van de meeting) bevat de volledige samenvatting. Tik op **Notities lezen** om die te openen. Een volgende stap die niemand anders heeft opgepakt, is voor jou.

De audio wordt zowel van het horloge als van de telefoon verwijderd zodra je Machine bevestigt dat elk fragment is ontvangen. Er gaat niets naar derden buiten de AI-provider die op je Machine is ingesteld.

## De hele dag luisteren

Dit is een experiment dat standaard uitstaat. Je kunt het zelf inschakelen met `"wear_listen_all_day": true` in `config.json` op je Machine. De functie is nergens anders beschikbaar. Daarna staat **De hele dag luisteren** op het hoofdscherm van het horloge.

Als de functie luistert, staat **De hele dag luisteren** bovenaan het hoofdscherm, met een rode stip. De wijzerplaat toont ook een activiteitsicoon. Tik één keer om te pauzeren en de microfoon uit te zetten. Tik op **Stoppen met luisteren** om te stoppen.

Het horloge houdt alleen stemmen bij: geluid met de toonhoogte van iemand die praat, die verandert zoals de toonhoogte van een stem. Elk spraakfragment, dat eindigt na een minuut stilte of na 10 minuten, wordt naar je Machine gestuurd. Valt een fragment tijdens een meeting in de agenda, dan wordt het aan de notities van die meeting toegevoegd.

De rest wordt stilletjes opgeslagen als gesprekken. Fragmenten die een paar minuten of minder uit elkaar liggen, worden samengevoegd tot één gesprek met één transcriptie en één set notities. Ze zijn doorzoekbaar en komen in je Graph en geheugen terecht, net als je andere bronnen, maar maken geen to-do ‘Notities van je opname’ aan. Alleen een echte vervolgactie wordt een to-do, bijvoorbeeld iets wat je hebt beloofd of wat iemand je heeft gevraagd. Het gesprek is dan de bron.

Stilte, geluid zoals geritsel, voetstappen of verkeer, een constante brom zoals van een ventilator of koelkast, en korte geluiden verlaten het horloge nooit. Dat geldt ook voor een fragment met maar een beetje stemgeluid en voor muziek met bijna geen pauzes, zoals veel popmuziek. Gesprekken op tv of met zachte muziek op de achtergrond worden bewaard. Gesprekken boven muziek die bijna even hard staat, worden mogelijk niet bewaard. De audio van elk fragment wordt van het horloge en de telefoon verwijderd zodra je Machine die heeft ontvangen.

Na een app-update, een herstart van het horloge of wanneer het horloge de functie stopt om geheugen te besparen, kan Android een app de microfoon niet vanzelf weer laten aanzetten. Op de wijzerplaat en in meldingen staat dan **Luisteren gestopt na update** (of na een herstart). Tik één keer om weer te luisteren. Als je zelf hebt gepauzeerd of gestopt, blijft dat zo en wordt er niets getoond.

Een open microfoon kost batterij. Daarom neemt het horloge bij stilte alleen af en toe geluid op: een halve seconde luisteren om de 5 seconden, met de microfoon uit en het horloge in de slaapstand tussendoor. Zodra het iets hoort dat een stem kan zijn, blijft de microfoon aan tot het spraakfragment eindigt. Daardoor mis je meestal de eerste 2 of 3 seconden van een gesprek, en soms tot ongeveer 5 seconden. Korte opmerkingen werden toch al niet bewaard.

De microfoon gaat ook vanzelf uit als het horloge niet om je pols zit, in bedtijdmodus staat of in theatermodus staat. Op het hoofdscherm staat dan **Niet om de pols: microfoon uit** of **Bedtijd: microfoon uit**. Zodra je het horloge weer omdoet, gaat het luisteren vanzelf verder. Niet elk horloge laat apps weten wanneer je het afdoet.

Om minder data te versturen, comprimeert het horloge de audio tot ongeveer een tiende van de oorspronkelijke grootte (met een bijgewerkte telefoonapp). Het verstuurt de audio om de paar minuten in batches in plaats van elke 30 seconden, en meteen wanneer het horloge wordt opgeladen. Daarom kunnen de notities een paar minuten later binnenkomen.

Een tweede experiment, `"listen_richer_notes": true`, maakt de notities uitgebreider. Een fragment wordt alleen gekoppeld aan een meeting waaraan je deelneemt: nooit aan een meeting die je hebt afgewezen, een meeting van een collega in een gedeelde agenda waaraan jij niet deelneemt, of een focusblok. Als die meeting een eigen transcriptie heeft, van Google Meet, Zoom of een andere meetingapp, worden de notities na afloop van de meeting op basis daarvan geschreven.

Als deze functie aanstaat, krijgt een gesprek buiten een meeting een korte titel die aangeeft waar het over ging, in plaats van ‘Gesprek’.

Een derde experiment, `"listen_voice_labels": true`, geeft aan wie wat heeft gezegd. Je Machine herkent zelf wie er praat: jouw bijdragen staan als ‘Jij’ vermeld, die van anderen als ‘Spreker 2’, ‘Spreker 3’ enzovoort. In de notities wordt elke belofte toegewezen aan de persoon die die heeft gedaan. Als de deelnemers aan de meeting of een hardop genoemde naam duidelijk maken om wie het gaat, gebruiken de notities die naam.

Je Machine leert je stem alleen herkennen via je eigen spraakinput. Gebruik spraakinput eerst ongeveer een minuut in totaal. Wat je Machine leert, blijft op je Machine. Met **Instellingen**, **Algemeen**, **Je stem** en **Verwijderen** wis je die gegevens. Andere sprekers worden alleen herkend zolang een fragment wordt verwerkt en worden nooit opgeslagen. Hiervoor verlaat er geen audio je Machine. De labels kunnen soms verkeerd zijn, vooral bij korte opmerkingen.

Onder **Stoppen met luisteren** toont het horloge na 15 minuten het batterijverbruik per uur, gevolgd door het batterijniveau bij de start van het luisteren en nu. Tijd aan de oplader telt niet mee. De meting begint opnieuw zodra je het horloge van de oplader haalt. Nadat je stopt, blijft de laatste meting staan. Vertel de mensen om je heen wanneer de functie aanstaat.

## Als je telefoon niet in de buurt is

Als je telefoon niet in de buurt is, staat er **Telefoon niet verbonden** op het horloge. Voor live **Praten** heb je je telefoon nodig. De functie start pas als de verbinding is hersteld. Acties zoals **To-do toevoegen**, **Als gedaan markeren**, **Snoozen** en opgenomen meetingfragmenten blijven privé in de wachtrij op het horloge staan. Ze worden automatisch verstuurd zodra je telefoon weer verbinding maakt. Als je Machine niet bereikbaar is, blijven ze in de wachtrij staan en wordt het opnieuw geprobeerd.

Een opname die nog moet worden verstuurd, wordt nooit automatisch verwijderd. Onder **Meeting opnemen** staat de opname met de opties **Nu versturen** en **Weggooien**.

Alles in de wachtrij hoort bij de Machine waarop je telefoon was ingelogd toen je het maakte. Als je telefoon nu bij een andere Machine is ingelogd, verwijdert het horloge de items en laat het je dat weten, in plaats van ze naar die andere Machine te sturen.
