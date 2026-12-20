---
title: Wear OS-app voor horloges
area: getting-started
summary: Voeg met je stem to-do's toe, krijg direct antwoord, praat met The Machine, neem meetingnotities op en luister de hele dag (experiment) vanaf een Wear OS-horloge.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 7df6d003d5662a48
---
De Wear OS-app wordt meegeleverd met [The Machine voor Android](mobile-app.md) op Google Play (Wear OS 4 en hoger). De app gebruikt de bestaande login op je gekoppelde Android-telefoon. Je hoeft je horloge niet apart te koppelen of erop in te loggen.

Je horloge bewaart nooit het adres, de cookies of de inloggegevens van je Machine. Elk verzoek gaat via Google's Wearable Data Layer van je horloge naar de telefoonapp. Je telefoon communiceert met je Machine.

## Instellen

1. Installeer The Machine op je Android-telefoon via Google Play en log in.
2. Open Google Play op je Wear OS-horloge en installeer The Machine onder Apps op je telefoon.
3. Je to-do's komen vanzelf op je horloge binnen, zonder dat je de telefoonapp hoeft te openen. Tot de eerste to-do's binnenkomen, zie je **Bijwerken…**.
4. Optioneel: voeg de tegel **To-do toevoegen**, de tegel **Praten**, de tegel **To-do's** en de wijzerplaatcomplicatie **To-do's** toe.

## Met je stem een to-do toevoegen

**To-do toevoegen** is de eerste knop op het hoofdscherm van je horloge en heeft een eigen tegel. Druk erop en zeg wat er moet gebeuren. Je horloge luistert meteen. Zodra je stopt met praten, voegt je Machine het toe als to-do, net als **Nieuwe to-do** in de app. **Toegevoegd** toont de titel. Een paar minuten lang kun je de to-do verwijderen met **Ongedaan maken**, alsof je die nooit hebt toegevoegd. Wil je liever typen? Druk dan op **Toetsenbord**. De eerste keer vraagt je horloge om toegang tot de microfoon.

Als je telefoon niet in de buurt is, bewaart je horloge de to-do. Zodra je telefoon weer in de buurt is, gaat de to-do naar je Machine.

## Direct antwoord

Stel The Machine in als de app voor de digitale assistent die je opent door lang te drukken op je horloge. Druk dan lang en stel je vraag. Een paar veelgestelde vragen worden in ongeveer een seconde beantwoord aan de hand van de to-do's en meetings die al op je horloge staan, zonder AI-verzoek:

- 'Wat staat er op mijn lijst?': het aantal to-do's in **Voor jou** en de eerste drie.
- 'Wat is het volgende?': de bovenste to-do in **Voor jou**.
- 'Is er iets dringends?': to-do's met een deadline vandaag of een verlopen deadline.
- 'Wat is mijn volgende meeting?': de volgende meeting binnen 24 uur en het tijdstip.
- 'Voeg … toe aan mijn lijst' of 'Herinner me eraan om …': voegt een to-do toe, net als **To-do toevoegen**.

Je horloge herkent deze vragen in de taal die erop is ingesteld. Tik op een to-do in het antwoord om die te openen, of tik op **Praten** om verder te gaan. Met elke andere vraag start meteen **Praten**. Stel je vraag daar opnieuw. Als je dezelfde vragen stelt via **To-do toevoegen**, krijg je antwoord in plaats van dat er een to-do wordt aangemaakt.

## Praat live vanaf je pols

Tik op **Praten** op het hoofdscherm of op de tegel **Praten**, of stel de assistent die je opent door lang te drukken een andere vraag, om de volledige Talk in de zijbalk te starten. Die doorloopt **Voor jou** stap voor stap, leest concepten voor en past ze aan, snoozet ze, markeert ze als gedaan, voegt to-do's toe, zoekt mensen, projecten, meetings en beloftes op, onthoudt eerdere gesprekken en ondersteunt 'doe het' en 'meld een bug'. Lees meer over [Live praten](talk-live.md#on-your-watch).

Als een andere app The Machine opent, wacht Talk tot je op **Praten** tikt.

Open een to-do op je horloge en tik op **Praten** om alleen over die to-do te praten (maximaal 10 minuten; Talk in de zijbalk duurt maximaal 30 minuten, met een aftelling in de laatste minuut).

De audio wordt opgenomen met de microfoon en luidspreker van je horloge, of met verbonden Bluetooth-oordopjes als die beschikbaar zijn, en wordt gestreamd via je gekoppelde Android-telefoon. Praat erdoorheen om te onderbreken. De microfoon van je horloge staat alleen aan wanneer **Live** actief is en het geluid niet is gedempt. Audio wordt nooit opgeslagen. Dankzij een actieve taak blijft Talk werken als het scherm uitstaat. Zeg gedag om het gesprek te beëindigen.

Als de verbinding met je telefoon even wegvalt, toont je horloge **Opnieuw verbinden…** en wordt hetzelfde Talk-gesprek hervat. Als Talk al openstaat op je computer, biedt je horloge **Beëindigen en hier starten** aan.

Bij versturen met je stem worden dezelfde regels gebruikt als op je Machine: het volledige concept wordt hardop voorgelezen (ontvangers, Cc, Bcc, onderwerp, bestanden en tekst), alleen een duidelijke bevestiging verstuurt het bericht, **Ongedaan maken** telt af op het horlogescherm en met je stem, en te lange concepten wachten tot je het scherm van je telefoon of computer gebruikt.

Je horloge toont geen concepten en markeert ze niet als gelezen. Je kunt concepten zelf lezen op je telefoon of computer.

## To-do's om je pols

Voeg de complicatie **To-do's** toe aan je wijzerplaat om te zien hoeveel to-do's er in **Voor jou** staan. Dat is hetzelfde aantal als bij **Voor jou** in de app. Tik erop om de horloge-app te openen. De tegel **To-do's** toont de eerste 3 titels. De horloge-app toont alle to-do's in **Voor jou**, in dezelfde volgorde als in de app. Verzoeken vanuit je Fleet en to-do's na de eerste 100 blijven op je telefoon. Onderaan de lijst staat hoeveel het er zijn.

Tik op een to-do om de titel, een samenvatting van één regel en de deadline te lezen ('Deadline morgen', 'Deadline do'). Tik daarna op **Praten**, **Als gedaan markeren** of **Snoozen**. Je kunt niet rechtstreeks iets versturen vanaf je horloge. Versturen kan alleen via het voorlezen en bevestigen in Talk, of via je telefoon of computer.

Om batterij te besparen, vraagt je horloge niet op een vast tijdstip om updates. Je telefoon stuurt nieuwe to-do's zodra je Machine een update verstuurt, na een actie en elke 15 minuten wanneer een horloge is gekoppeld, ook als de telefoonapp gesloten is. Als je de horloge-app, tegel of complicatie opent terwijl de to-do's ouder zijn, vraagt je horloge je telefoon om nieuwe to-do's.

## Meetingnotities opnemen

Tik op **Meeting opnemen** op je horloge of op de tegel **Praten**. Op het scherm staat een herinnering om de mensen in de meeting te vertellen dat de opname aanstaat. De opname begint pas als je op **Opname starten** drukt.

Tijdens de opname toont je horloge een live timer, de knoppen **Pauzeren** en **Stoppen**, en een actieve melding op de wijzerplaat. Je kunt maximaal 2 uur opnemen. Met **Pauzeren** zet je de microfoon uit en stopt de timer. Met **Hervatten** ga je verder met dezelfde opname.

De audio wordt in fragmenten van 30 seconden naar je telefoon gestreamd. Je Machine zet die om naar tekst, net als bij [spraak invoeren](voice-input.md), koppelt de opname aan de meeting in je agenda die ermee overlapt (alleen als er precies één is) en maakt meetingnotities en vervolg-to-do's. Als er geen enkele meeting overlapt, worden de notities opgeslagen als je eigen notities.

Wanneer de notities klaar zijn, laten je telefoon en horloge **Notities klaar** zien. Een to-do met de titel **Notities van je opname van 14:02** (of **Notities van** gevolgd door de naam van de meeting) bevat de volledige samenvatting. Tik op **Notities lezen** om die te openen. Een vervolgstap waar niemand anders zich over ontfermt, is voor jou.

De audio wordt van je horloge en telefoon verwijderd zodra je Machine bevestigt dat elk fragment is ontvangen. Er gaat niets naar derden, behalve naar de AI-provider die voor je Machine is ingesteld.

## De hele dag luisteren

Een experiment dat standaard uitstaat. Je kunt het zelf inschakelen met `"wear_listen_all_day": true` in je Machine's `config.json`. Het is nergens anders beschikbaar. Daarna staat **De hele dag luisteren** op het hoofdscherm van je horloge.

Terwijl je horloge luistert, staat **De hele dag aan het luisteren** bovenaan het hoofdscherm, met een rood punt. De wijzerplaat toont het actieve pictogram. Met één tik pauzeer je het luisteren en zet je de microfoon uit. Tik op **Stoppen met luisteren** om te stoppen.

Je horloge houdt alleen stemmen bij: geluid met de toonhoogte van iemand die praat. Elk spraakfragment, dat eindigt na een minuut stilte of na 10 minuten, gaat naar je Machine. Een fragment tijdens een meeting in je agenda wordt aan de notities van die meeting toegevoegd.

De rest wordt stilletjes opgeslagen als gesprekken. Fragmenten die een paar minuten of minder uit elkaar liggen, worden samengevoegd tot één gesprek met één transcriptie en één set notities. Ze zijn doorzoekbaar en vullen je Graph en geheugen aan, net als je andere bronnen, maar maken geen to-do 'Notities van je opname' aan. Alleen een echte vervolgstap wordt een to-do, bijvoorbeeld iets wat je hebt beloofd of waar iemand je om heeft gevraagd. Het gesprek is dan de bron.

Stilte, geluiden zoals geritsel, voetstappen of verkeer en korte geluiden verlaten je horloge nooit. De audio van elk fragment wordt van je horloge en telefoon verwijderd zodra je Machine die heeft ontvangen.

Na een app-update, een herstart van je horloge of als je horloge het luisteren stopt om geheugen te besparen, kan Android een app niet zelf de microfoon weer laten inschakelen. Je horloge toont dan **Luisteren gestopt na een update** (of na een herstart) op de wijzerplaat en in meldingen. Met één tik start je het luisteren opnieuw. Als je het luisteren hebt gepauzeerd of gestopt, blijft dat zo en wordt er niets getoond.

De microfoon blijft de hele dag aan, wat batterij kost. Onder **Stoppen met luisteren** toont je horloge het batterijniveau toen het luisteren begon, het huidige niveau en het verbruik per uur nadat er 15 minuten zijn verstreken. Nadat je stopt, blijft die laatste meting staan. Vertel de mensen om je heen wanneer het luisteren aanstaat.

## Als je telefoon niet in de buurt is

Als je telefoon niet in de buurt is, toont je horloge **Telefoon niet verbonden**. Voor live **Praten** heb je je telefoon nodig. Talk start pas weer zodra de verbinding is hersteld. Acties zoals **To-do toevoegen**, **Als gedaan markeren** en **Snoozen**, en opgenomen meetingfragmenten, blijven privé in de wachtrij op je horloge staan. Ze worden automatisch verstuurd zodra je telefoon weer verbinding heeft. Als je Machine niet bereikbaar is, blijven ze in de wachtrij staan en wordt het opnieuw geprobeerd.

Een opname die klaarstaat om te versturen, wordt nooit vanzelf verwijderd. Bij **Meeting opnemen** staat die in de lijst met **Nu versturen** en **Weggooien**.

Alles wat in de wachtrij staat, hoort bij de Machine waarop je telefoon was ingelogd toen je het maakte. Als je telefoon nu is ingelogd op een andere Machine, verwijdert je horloge het item en laat het je dat weten in plaats van het daarheen te versturen.
