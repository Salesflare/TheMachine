---
title: Wear OS-app voor je horloge
area: getting-started
summary: Voeg met je stem een to-do toe, praat met The Machine, beheer je to-do's en neem meetingnotities op met een Wear OS-horloge.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: 229bf4a85c0a9134
---
De Wear OS-companion-app wordt meegeleverd met [The Machine voor Android](mobile-app.md) op Google Play (Wear OS 4 en hoger). De app gebruikt de bestaande login op je gekoppelde Android-telefoon. Je hoeft je horloge niet apart te koppelen of erop in te loggen.

Je horloge bewaart nooit het adres, de cookies of de inloggegevens van je Machine. Elk verzoek gaat via Google's Wearable Data Layer van je horloge naar de telefoonapp. De telefoon communiceert met je Machine.

## Instellen

1. Installeer The Machine op je Android-telefoon via Google Play en log in.
2. Open Google Play op je Wear OS-horloge en installeer The Machine bij Apps op je telefoon.
3. Je to-do's komen vanzelf vanaf je telefoon binnen, zonder dat je de telefoonapp hoeft te openen. Tot de eerste to-do's binnenkomen, zie je **Bijwerken…** op je horloge.
4. Optioneel: voeg de tegel **To-do toevoegen**, de tegel **Praten**, de tegel **To-do's** en de wijzerplaatcomplicatie **To-do's** toe.

## Een to-do inspreken

**To-do toevoegen** is de eerste knop op het hoofdscherm van je horloge en heeft ook een eigen tegel. Druk erop en spreek in wat er moet gebeuren. Je horloge luistert meteen. Als je stopt met praten, voegt je Machine het toe als to-do, net als met **Nieuwe to-do** in de app. **Toegevoegd** toont de titel. Een paar minuten lang kun je de to-do met **Ongedaan maken** verwijderen alsof je hem nooit hebt toegevoegd. Wil je in plaats daarvan typen, druk dan op **Toetsenbord**. De eerste keer vraagt je horloge om toegang tot de microfoon.

Als je telefoon niet in de buurt is, bewaart je horloge de to-do. Zodra je telefoon weer in de buurt is, stuurt het horloge hem naar je Machine.

## Live praten om je pols

Tik op **Praten** op het hoofdscherm of op de tegel **Praten**, of stel The Machine in als de digitale assistent die opent als je de knop op je horloge ingedrukt houdt. Zo start de volledige Talk in de zijbalk. Die loopt **Voor jou** één voor één door, leest concepten voor en wijzigt ze, snoozet to-do's, markeert ze als gedaan, voegt to-do's toe, zoekt mensen, projecten, meetings en beloftes op, onthoudt eerdere gesprekken en ondersteunt opdrachten als 'doe het' en 'meld een bug'. Lees meer in [Live praten](talk-live.md#on-your-watch).

Als een andere app The Machine opent, wacht Talk tot je op **Praten** tikt.

Open een to-do op je horloge en tik op **Praten** om alleen over die to-do te praten (maximaal 10 minuten; Talk in de zijbalk duurt maximaal 30 minuten en toont een aftelling in de laatste minuut).

Je horloge gebruikt de microfoon en luidspreker, of verbonden Bluetooth-oordopjes als die aanwezig zijn. Het geluid wordt via je gekoppelde Android-telefoon gestreamd. Praat erdoorheen om te onderbreken. De microfoon van je horloge staat alleen aan wanneer **Live** actief is en het geluid niet is gedempt. Audio wordt nooit opgeslagen. Een activiteit op de achtergrond houdt Talk gaande als het scherm uitstaat. Als je afscheid neemt, wordt Talk beëindigd.

Als de verbinding met je telefoon even wegvalt, toont je horloge **Opnieuw verbinden…** en hervat het hetzelfde gesprek. Als Talk al op je computer openstaat, biedt je horloge **Beëindigen en hier starten** aan.

Bij versturen met je stem gelden dezelfde regels als op je Machine: het volledige concept wordt voorgelezen (ontvangers, Cc, Bcc, onderwerp, bestanden en tekst), alleen een duidelijk 'ja' verstuurt het, **Ongedaan maken** telt af op het horlogescherm en met je stem, en te lange concepten wachten tot je telefoonscherm of computerscherm beschikbaar is.

## To-do's om je pols

Voeg de complicatie **To-do's** aan je wijzerplaat toe om te zien hoeveel to-do's er bij **Voor jou** staan. Dat is hetzelfde aantal als **Voor jou** in de app toont. Tik erop om de horloge-app te openen. De tegel **To-do's** toont de eerste 3 titels. De horloge-app toont alles van **Voor jou**, in dezelfde volgorde als in de app. Verzoeken van je Fleet en to-do's na de eerste 100 blijven op je telefoon. Onderaan de lijst staat hoeveel het er zijn.

Tik op een to-do om de titel, samenvatting van één regel en deadline te bekijken ('Deadline morgen', 'Deadline do'). Tik daarna op **Praten**, **Als gedaan markeren** of **Snoozen**. Er is geen directe knop om iets te versturen op het horloge. Versturen kan alleen via het voorlezen en de bevestiging in Talk, of op je telefoon of computer.

Om de batterij te sparen, controleert je horloge niet met vaste tussenpozen op updates. Je telefoon stuurt nieuwe to-do's door zodra je Machine een update verstuurt, na een actie en elke 15 minuten zolang er een horloge is gekoppeld, ook als de telefoonapp gesloten is. Als je de horloge-app, tegel of complicatie opent terwijl de to-do's ouder zijn, vraagt je horloge je telefoon om nieuwe to-do's.

## Meetingnotities opnemen

Tik op **Meeting opnemen** op je horloge of op de tegel **Praten**. Op het scherm staat een herinnering om de anderen in de meeting te vertellen dat de opname aanstaat. De opname begint pas als je op **Opname starten** drukt.

Tijdens de opname toont je horloge een timer die live aftelt, de knoppen **Pauzeren** en **Stoppen**, en een indicator op de wijzerplaat. Je kunt maximaal 2 uur opnemen. Met **Pauzeren** zet je de microfoon uit en stopt de timer. Met **Hervatten** ga je verder met dezelfde opname.

De audio wordt in clips van 30 seconden naar je telefoon gestreamd. Je Machine zet die om naar tekst, zoals bij [spraak invoeren](voice-input.md), koppelt de opname aan de agenda-meeting waarmee die overlapt (alleen als dat er precies één is) en maakt meetingnotities en vervolgto-do's. Als er geen overlappende meeting is, worden de notities opgeslagen als je eigen notities.

Als de notities klaar zijn, tonen je telefoon en horloge **Notities klaar**. Een to-do met de titel **Notities van je opname van 14:02** (of **Notities van** gevolgd door de naam van de meeting) opent ze. Een vervolgstap waar niemand anders mee aan de slag is gegaan, komt bij jou terecht.

Zodra je Machine bevestigt dat een clip is ontvangen, wordt de audio van zowel je horloge als je telefoon verwijderd. Er gaat niets naar derden buiten de AI-provider die je voor je Machine hebt ingesteld.

## Als je telefoon niet in de buurt is

Als je telefoon niet in de buurt is, toont je horloge **Telefoon niet verbonden**. Live **Praten** vereist je telefoon en start pas zodra die weer verbonden is. Acties zoals **To-do toevoegen**, **Als gedaan markeren** en **Snoozen**, en opgenomen meetingclips, blijven privé in de wachtrij op je horloge en worden automatisch verstuurd zodra je telefoon weer verbonden is. Als je Machine niet bereikbaar is, blijven ze in de wachtrij en probeert je horloge het opnieuw.

Een opname die nog verstuurd moet worden, wordt nooit vanzelf verwijderd. Bij **Meeting opnemen** zie je de opname met de opties **Nu versturen** en **Weggooien**.

Alles wat in de wachtrij staat, hoort bij de Machine waarop je telefoon was ingelogd toen je het maakte. Als je telefoon nu op een andere Machine is ingelogd, verwijdert je horloge het item en laat het je dat weten, in plaats van het naar die Machine te versturen.
