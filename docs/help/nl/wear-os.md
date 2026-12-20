---
title: Wear OS-app voor je horloge
area: getting-started
summary: Voeg met je stem to-do's toe, krijg direct antwoord, praat met The Machine, neem meetingnotities op en luister de hele dag (een experiment) vanaf een Wear OS-horloge.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: c5b2e0215267dc3c
---
De Wear OS-app wordt meegeleverd met [The Machine voor Android](mobile-app.md) op Google Play (Wear OS 4 en hoger). De app gebruikt de bestaande login op je gekoppelde Android-telefoon. Je hoeft het horloge niet apart te koppelen of erop in te loggen.

Je Machine-adres, cookies en inloggegevens worden nooit op het horloge opgeslagen. Elk verzoek gaat via Google's Wearable Data Layer van het horloge naar de telefoonapp. De telefoon communiceert met je Machine.

## Instellen

1. Installeer The Machine op je Android-telefoon via Google Play en log in.
2. Open Google Play op je Wear OS-horloge en installeer The Machine onder Apps op je telefoon.
3. Je to-do's komen vanzelf vanaf je telefoon binnen, zonder dat je de telefoonapp hoeft te openen. Tot de eerste to-do's binnenkomen, staat er **Bijwerken…** op het horloge.
4. Optioneel: voeg de tegel **To-do toevoegen**, de tegel **Praten**, de tegel **To-do's** en de wijzerplaatcomplicatie **To-do's** toe.

## Een to-do toevoegen met je stem

**To-do toevoegen** is de eerste knop op het hoofdscherm van je horloge en heeft een eigen tegel. Druk erop en zeg wat er moet gebeuren. Het horloge luistert meteen. Zodra je klaar bent met praten, voegt je Machine het toe als to-do, net als met **Nieuwe to-do** in de app. **Toegevoegd** toont de titel. Je kunt de to-do een paar minuten lang verwijderen met **Ongedaan maken**, alsof je hem nooit hebt toegevoegd. Wil je liever typen, druk dan op **Toetsenbord**. De eerste keer vraagt het horloge toegang tot de microfoon.

Zonder telefoon in de buurt bewaart het horloge de to-do. Zodra je telefoon er weer is, wordt de to-do naar je Machine gestuurd.

## Direct antwoord

Stel The Machine in als de app voor de digitale assistent op je horloge, houd de knop lang ingedrukt en stel je vraag. Een paar veelgestelde vragen worden binnen ongeveer een seconde beantwoord aan de hand van de to-do's en meetings die al op je horloge staan, zonder AI-aanroep:

- 'Wat staat er op mijn lijst?': het aantal to-do's in **Voor jou** en de eerste drie.
- 'Wat is de volgende?': de bovenste to-do in **Voor jou**.
- 'Is er iets dringends?': to-do's met een deadline vandaag of een verstreken deadline.
- 'Wat is mijn volgende meeting?': de eerstvolgende meeting binnen 24 uur en het tijdstip.
- 'Voeg … toe aan mijn lijst' of 'Herinner me eraan om …': voegt een to-do toe, net als **To-do toevoegen**.

Het horloge herkent deze vragen in de eigen taal. Tik op een to-do in het antwoord om die te openen, of tik op **Praten** om verder te gaan. Alles wat je anders vraagt, start meteen **Praten**. Stel je vraag daar opnieuw. Als je dezelfde vragen stelt via **To-do toevoegen**, krijg je antwoord in plaats van dat er een to-do wordt aangemaakt.

## Live praten vanaf je pols

Tik op **Praten** op het hoofdscherm of op de tegel **Praten**, of stel de assistent die je opent door de knop lang ingedrukt te houden een andere vraag. Zo start je de volledige Talk in de zijbalk. Die loopt **Voor jou** stap voor stap door, leest concepten voor en past ze aan, snoozet ze, markeert ze als gedaan, voegt to-do's toe, zoekt mensen, projecten, meetings en beloftes op, onthoudt eerdere gesprekken en begrijpt 'doe het' en 'meld een bug'. Bekijk [Live praten](talk-live.md#on-your-watch).

Als een andere app The Machine opent, wacht Praten tot je op **Praten** tikt.

Open een to-do op het horloge en tik op **Praten** om alleen over die to-do te praten (maximaal 10 minuten; Praten in de zijbalk duurt maximaal 30 minuten, met een aftelling in de laatste minuut).

Je gebruikt de microfoon en luidspreker van het horloge, of aangesloten Bluetooth-oordopjes als die beschikbaar zijn. De audio wordt via je gekoppelde Android-telefoon gestreamd. Praat eroverheen om te onderbreken. De microfoon van het horloge staat alleen aan wanneer **Live** actief is en het geluid niet is gedempt. Audio wordt nooit opgeslagen. Een activiteit op de achtergrond houdt Praten actief als het scherm uit is. Als je afscheid neemt, wordt het gesprek beëindigd.

Als de verbinding met je telefoon even wegvalt, toont het horloge **Opnieuw verbinden…** en wordt hetzelfde gesprek met Praten hervat. Als Praten al openstaat op je computer, biedt het horloge **Beëindigen en hier starten** aan.

Versturen met je stem volgt dezelfde regels als op je Machine: het volledige concept wordt hardop voorgelezen (ontvangers, Cc, Bcc, onderwerp, bestanden en tekst), alleen een duidelijk ja verstuurt het, **Ongedaan maken** telt af op het horlogescherm en met je stem, en te lange concepten wachten tot je het scherm van je telefoon of computer gebruikt.

Het horloge toont geen concepten en markeert ze niet als gelezen. Je kunt concepten zelf lezen op je telefoon of computer.

## To-do's om je pols

Voeg de complicatie **To-do's** toe aan je wijzerplaat om te zien hoeveel to-do's er in **Voor jou** staan. Het aantal is hetzelfde als in de app. Tik erop om de horloge-app te openen. De tegel **To-do's** toont de eerste 3 titels. De horloge-app toont alle to-do's in **Voor jou**, in dezelfde volgorde als in de app. Vragen uit je Fleet en to-do's na de eerste 100 blijven op je telefoon. Aan het einde van de lijst staat hoeveel het er zijn.

Tik op een to-do om de titel, een samenvatting van één regel en de deadline te lezen ('Deadline morgen', 'Deadline do'). Tik daarna op **Praten**, **Als gedaan markeren** of **Snoozen**. Er is geen knop om rechtstreeks te versturen op het horloge. Versturen kan alleen via de voorlezing en bevestiging in Praten, of op je telefoon of computer.

Om de batterij te sparen, vraagt het horloge niet periodiek om updates. Je telefoon stuurt nieuwe to-do's zodra je Machine een update verstuurt, na een actie en elke 15 minuten als er een horloge is gekoppeld, ook wanneer de telefoonapp gesloten is. Als je de horloge-app, tegel of complicatie opent terwijl de to-do's ouder zijn dan dat, vraagt het horloge je telefoon om nieuwe to-do's.

## Meetingnotities opnemen

Tik op **Meeting opnemen** op het horloge of op de tegel **Praten**. Op het scherm staat een herinnering om de mensen in de meeting te vertellen dat de opname loopt. De opname begint pas als je op **Opname starten** drukt.

Tijdens de opname toont het horloge een live timer, de knoppen **Pauzeren** en **Stoppen** en een indicator op de wijzerplaat. Je kunt maximaal 2 uur opnemen. **Pauzeren** schakelt de microfoon uit en stopt de timer. Met **Hervatten** ga je verder met dezelfde opname.

De audio wordt in fragmenten van 30 seconden naar je telefoon gestreamd. Je Machine transcribeert die net als bij [spraak invoeren](voice-input.md), koppelt de opname aan de afspraak in de agenda die ermee overlapt (alleen als er precies één is) en maakt meetingnotities en vervolgto-do's. Als er geen afspraak mee overlapt, worden de notities als van jezelf opgeslagen.

Als de notities klaar zijn, tonen je telefoon en horloge **Notities klaar**. Een to-do met de naam **Notities van je opname van 14:02** (of **Notities van** de naam van de meeting) opent de notities. Een vervolgstap die niemand anders heeft opgepakt, is voor jou.

De audio wordt van zowel het horloge als de telefoon verwijderd zodra je Machine bevestigt dat het elk fragment heeft ontvangen. Er gaat niets naar derden buiten de AI-provider die voor je Machine is ingesteld.

## De hele dag luisteren

Dit is een experiment dat standaard uitstaat. Je kunt het zelf inschakelen met `"wear_listen_all_day": true` in de `config.json` van je Machine. Het is nergens anders beschikbaar. Daarna toont het hoofdscherm van het horloge **De hele dag luisteren**.

Terwijl het horloge luistert, staat **De hele dag luisteren** bovenaan het hoofdscherm, met een rode stip. Ook toont de wijzerplaat het bijbehorende activiteitsicoon. Met één tik pauzeer je het luisteren en gaat de microfoon uit. Met **Stoppen met luisteren** beëindig je het.

Het horloge bewaart alleen stemgeluid: geluid met de toonhoogte van iemand die praat. Elk praatfragment, dat eindigt na een minuut stilte of na 10 minuten, wordt naar je Machine gestuurd. Een fragment tijdens een meeting in je agenda wordt toegevoegd aan de notities van die meeting.

De rest wordt ongemerkt als gesprekken bewaard: fragmenten met hooguit een paar minuten ertussen worden samengevoegd tot één gesprek, met één transcriptie en één set notities. Ze zijn beschikbaar in Zoeken, je Graph en je geheugen, net als je andere bronnen, maar maken geen to-do 'Notities van je opname' aan. Alleen een echte vervolgactie wordt een to-do, bijvoorbeeld iets wat je hebt beloofd of iemand je heeft gevraagd, met het gesprek als bron.

Stilte, geluiden zoals geritsel, voetstappen of verkeer en korte geluiden verlaten het horloge nooit. De audio van elk fragment wordt van het horloge en de telefoon verwijderd zodra je Machine die heeft ontvangen.

Na een app-update, een herstart van het horloge of als het horloge het luisteren stopt om geheugen vrij te maken, kan Android de microfoon niet vanzelf weer inschakelen. Op de wijzerplaat en in meldingen toont het horloge dan **Luisteren gestopt na een update** (of na een herstart). Met één tik luister je weer. Als je zelf hebt gepauzeerd of gestopt, blijft dat zo en wordt er niets getoond.

De microfoon blijft de hele dag aan, wat batterij kost. Onder **Stoppen met luisteren** toont het horloge het batterijniveau toen het luisteren begon, het huidige niveau en het verbruik per uur zodra er 15 minuten zijn verstreken. Nadat je stopt, blijft de laatste meting staan. Vertel de mensen om je heen wanneer het luisteren aanstaat.

## Als je telefoon niet in de buurt is

Zonder telefoon in de buurt toont het horloge **Telefoon niet verbonden**. Live **Praten** vereist de telefoon en start pas weer zodra die opnieuw verbinding maakt. Acties zoals **To-do toevoegen**, **Als gedaan markeren**, **Snoozen** en opgenomen meetingfragmenten blijven privé op het horloge in de wachtrij staan. Ze worden automatisch verstuurd zodra je telefoon opnieuw verbinding maakt. Als je Machine niet bereikbaar is, blijven ze in de wachtrij staan en wordt het opnieuw geprobeerd.

Een opname die nog moet worden verstuurd, wordt nooit vanzelf verwijderd. Onder **Meeting opnemen** staat de opname met **Nu versturen** en **Weggooien**.

Alles in de wachtrij hoort bij de Machine waarop je telefoon was ingelogd toen je het maakte. Als je telefoon nu op een andere Machine is ingelogd, verwijdert het horloge het item en meldt het dat, in plaats van het naar die Machine te versturen.
