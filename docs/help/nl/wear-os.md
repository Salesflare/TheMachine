---
title: Wear OS-app voor je horloge
area: getting-started
summary: Voeg met je stem een to-do toe, krijg direct antwoord, praat met The Machine, beheer je to-do's en neem meetingnotities op met een Wear OS-horloge.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: 7228394e3f878ea0
---
De Wear OS-app wordt meegeleverd met [The Machine voor Android](mobile-app.md) op Google Play (Wear OS 4 en hoger). De app gebruikt de bestaande login op je gekoppelde Android-telefoon. Je hoeft je horloge niet apart te koppelen of in te loggen.

Op je horloge worden nooit het adres, de cookies of de inloggegevens van je Machine bewaard. Elk verzoek gaat via Google's Wearable Data Layer van je horloge naar de telefoonapp. De telefoon maakt verbinding met je Machine.

## Instellen

1. Installeer The Machine op je Android-telefoon via Google Play en log in.
2. Open Google Play op je Wear OS-horloge en installeer The Machine onder Apps op je telefoon.
3. Je to-do's komen vanzelf vanaf je telefoon binnen, zonder dat je de telefoonapp hoeft te openen. Tot de eerste to-do's binnenkomen, staat er **Bijwerken…** op je horloge.
4. Optioneel: voeg de tegel **To-do toevoegen**, de tegel **Praten**, de tegel **To-do's** en de complicatie **To-do's** aan je wijzerplaat toe.

## Een to-do met je stem toevoegen

**To-do toevoegen** is de eerste knop op het hoofdscherm van je horloge en heeft een eigen tegel. Druk erop en zeg wat er moet gebeuren. Je horloge luistert meteen. Zodra je klaar bent met praten, voegt je Machine het toe als to-do, net als **Nieuwe to-do** in de app. **Toegevoegd** toont de titel. Een paar minuten lang kun je de to-do met **Ongedaan maken** verwijderen alsof je hem nooit hebt toegevoegd. Wil je liever typen, druk dan op **Toetsenbord**. De eerste keer vraagt je horloge om toegang tot de microfoon.

Als je telefoon niet in de buurt is, bewaart je horloge de to-do. Zodra je telefoon er weer is, wordt de to-do naar je Machine gestuurd.

## Meteen antwoord

Stel The Machine in als de app voor je digitale assistent op je horloge, houd de knop lang ingedrukt en stel je vraag. Enkele veelgestelde vragen worden binnen ongeveer een seconde beantwoord op basis van de to-do's en meetings die al op je horloge staan, zonder AI-verzoek:

- ‘Wat staat er op mijn lijst?’: hoeveel to-do's er in **Voor jou** staan en de eerste drie.
- ‘Wat is de volgende?’: de bovenste to-do in **Voor jou**.
- ‘Is er iets dringends?’: to-do's met een deadline vandaag of die te laat zijn.
- ‘Wat is mijn volgende meeting?’: de eerstvolgende meeting in de komende 24 uur en wanneer die is.
- ‘Voeg … toe aan mijn lijst’ of ‘Herinner me eraan om …’: voegt een to-do toe, net als **To-do toevoegen**.

Je horloge herkent deze vragen in de taal die op je horloge is ingesteld. Tik op een to-do in het antwoord om die te openen, of tik op **Praten** om verder te gaan. Bij alle andere vragen start **Praten** meteen, dus stel je vraag daar opnieuw. Stel je dezelfde vragen via **To-do toevoegen**, dan krijg je antwoord in plaats van dat er een to-do wordt aangemaakt.

## Praat live vanaf je pols

Tik op **Praten** op het hoofdscherm of op de tegel **Praten**. Je kunt ook iets anders vragen aan de assistent die je opent door de knop lang ingedrukt te houden. Zo start je de volledige Talk in de zijbalk. Die doorloopt **Voor jou** één voor één, leest concepten voor en past ze aan, snoozet to-do's, markeert ze als gedaan, voegt to-do's toe, zoekt mensen, projecten, meetings en beloftes op, onthoudt eerdere gesprekken en ondersteunt ‘Doe het’ en ‘een bug melden’. Lees meer over [Live praten](talk-live.md#on-your-watch).

Als een andere app The Machine opent, wacht Talk tot je op **Praten** tikt.

Open een to-do op je horloge en tik op **Praten** om alleen over die to-do te praten (maximaal 10 minuten; Talk in de zijbalk duurt maximaal 30 minuten en toont in de laatste minuut een aftelling).

Je horloge gebruikt de microfoon en luidspreker van het horloge, of verbonden Bluetooth-oordopjes als die beschikbaar zijn. De audio wordt via je gekoppelde Android-telefoon gestreamd. Praat erdoorheen om te onderbreken. De microfoon van je horloge staat alleen aan wanneer **Live** actief is en het geluid niet gedempt is. Audio wordt nooit opgeslagen. Een activiteit die nog bezig is, houdt Talk actief wanneer het scherm uitstaat. Als je afscheid neemt, wordt Talk beëindigd.

Als de verbinding met je telefoon even wegvalt, toont je horloge **Opnieuw verbinden…** en hervat het dezelfde Talk. Als Talk al openstaat op je computer, biedt je horloge **Beëindigen en hier starten** aan.

Als je iets met je stem verstuurt, gelden dezelfde regels als op je Machine: het volledige concept wordt voorgelezen (ontvangers, Cc, Bcc, onderwerp, bestanden en tekst), alleen een duidelijke bevestiging verstuurt het bericht, **Ongedaan maken** telt af op het horlogescherm en via je stem, en te lange concepten wachten tot je telefoon of computerscherm beschikbaar is.

Je horloge toont geen concepten en markeert ze niet als gelezen. Je kunt concepten zelf lezen op je telefoon of computer.

## To-do's om je pols

Voeg de complicatie **To-do's** aan je wijzerplaat toe om te zien hoeveel to-do's er in **Voor jou** staan. Dat is hetzelfde aantal als bij **Voor jou** in de app. Tik erop om de horloge-app te openen. De tegel **To-do's** toont de titels van de drie bovenste to-do's. De horloge-app toont alles in **Voor jou**, in dezelfde volgorde als in de app. Verzoeken vanuit je Fleet en to-do's na de eerste 100 blijven op je telefoon. Onderaan de lijst staat hoeveel het er zijn.

Tik op een to-do om de titel, samenvatting van één regel en deadline te lezen (‘Deadline morgen’, ‘Deadline do’). Tik daarna op **Praten**, **Als gedaan markeren** of **Snoozen**. Je kunt niet rechtstreeks vanaf je horloge op de knop Versturen drukken. Versturen kan alleen via het voorlezen en de bevestiging in Talk, of vanaf je telefoon of computer.

Om de batterij te sparen, controleert je horloge niet met een timer of er updates zijn. De telefoon stuurt nieuwe to-do's door wanneer je Machine een update verstuurt, na een actie en elke 15 minuten zolang er een horloge is gekoppeld, ook als de telefoonapp gesloten is. Als je de horloge-app, tegel of complicatie opent terwijl de to-do's ouder zijn, vraagt die je telefoon om nieuwe to-do's.

## Meetingnotities opnemen

Tik op **Meeting opnemen** op je horloge of op de tegel **Praten**. Op het scherm staat een herinnering om de mensen in de meeting te vertellen dat de opname aanstaat. De opname begint pas als je op **Opname starten** drukt.

Tijdens het opnemen toont je horloge een timer die live wordt bijgewerkt, de knoppen **Pauzeren** en **Stoppen**, en een indicator op de wijzerplaat. Je kunt maximaal 2 uur opnemen. Met **Pauzeren** zet je de microfoon uit en stopt de timer. Met **Hervatten** ga je verder met dezelfde opname.

De audio wordt in fragmenten van 30 seconden naar je telefoon gestreamd. Je Machine zet de audio om in tekst, net als bij [spraak invoeren](voice-input.md), koppelt de opname aan de meeting in je agenda waarmee die overlapt (alleen als er precies één is) en maakt meetingnotities en vervolgto-do's. Als er geen overlappende meeting is, worden de notities als jouw eigen notities opgeslagen.

Wanneer de notities klaar zijn, tonen je telefoon en horloge **Notities klaar**. De to-do **Notities van je opname om 14:02** (of **Notities van** gevolgd door de naam van de meeting) opent de notities. Een vervolgstap waar niemand anders zich aan heeft verbonden, wordt aan jou toegewezen.

De audio wordt zowel van je horloge als van je telefoon verwijderd zodra je Machine bevestigt dat elk fragment is ontvangen. Er wordt niets naar derden gestuurd, behalve naar de AI-provider die je op je Machine hebt ingesteld.

## Als je telefoon niet in de buurt is

Als je telefoon niet in de buurt is, toont je horloge **Telefoon niet verbonden**. Voor live **Praten** is je telefoon nodig. Talk start pas weer zodra de verbinding is hersteld. Acties zoals **To-do toevoegen**, **Als gedaan markeren**, **Snoozen** en opgenomen meetingfragmenten blijven privé in de wachtrij op je horloge staan. Ze worden automatisch verstuurd zodra je telefoon weer verbinding heeft. Als je Machine niet bereikbaar is, blijven ze in de wachtrij en probeert je horloge het later opnieuw.

Een opname die nog moet worden verstuurd, wordt nooit automatisch verwijderd. Onder **Meeting opnemen** vind je de opname met **Nu versturen** en **Weggooien**.

Alles wat in de wachtrij staat, hoort bij de Machine waarop je telefoon was ingelogd toen je het aanmaakte. Als je telefoon nu is ingelogd op een andere Machine, verwijdert je horloge het uit de wachtrij en laat het weten, in plaats van het naar die Machine te sturen.
