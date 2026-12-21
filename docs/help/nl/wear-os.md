---
title: Wear OS-watchapp
area: getting-started
summary: Voeg to-do’s toe met je stem, krijg direct antwoord, praat met The Machine, neem meetingnotities op en luister de hele dag (experiment) vanaf een Wear OS-horloge.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 0d3f6cbaac4b34d6
---
De Wear OS-companionapp wordt meegeleverd met [The Machine voor Android](mobile-app.md) op Google Play (Wear OS 4 en hoger). De app gebruikt de bestaande login op je gekoppelde Android-telefoon. Je hoeft je horloge niet apart te koppelen of erop in te loggen.

Op je horloge staan nooit het adres van je Machine, cookies of inloggegevens. Elk verzoek gaat via Google's Wearable Data Layer van het horloge naar de telefoonapp, en de telefoon maakt verbinding met je Machine.

## Installeren

1. Installeer The Machine op je Android-telefoon via Google Play en log in.
2. Open Google Play op je Wear OS-horloge en installeer The Machine onder Apps op je telefoon.
3. Je to-do's worden vanzelf vanaf je telefoon geladen, zonder dat je de telefoonapp hoeft te openen. Tot de eerste to-do's binnenkomen, staat er **Bijwerken…** op het horloge.
4. Optioneel: voeg de tegel **To-do toevoegen**, de tegel **Praten**, de tegel **To-do's** en de complicatie **To-do's** aan je wijzerplaat toe.

## Een to-do toevoegen met je stem

**To-do toevoegen** is de eerste knop op het hoofdscherm van het horloge en heeft een eigen tegel. Druk erop en zeg wat er moet gebeuren. Het horloge luistert meteen. Zodra je stopt met praten, voegt je Machine het toe als to-do, net als **Nieuwe to-do** in de app. **Toegevoegd** toont de titel. Je kunt de to-do een paar minuten lang verwijderen met **Ongedaan maken**, alsof je hem nooit had toegevoegd. Wil je liever typen, druk dan op **Toetsenbord**. De eerste keer vraagt het horloge toegang tot de microfoon.

Als je telefoon niet in de buurt is, bewaart het horloge de to-do. Zodra je telefoon weer in de buurt is, stuurt het horloge de to-do naar je Machine.

## Direct antwoord

Stel The Machine in als de digitale assistent-app van je horloge en houd de knop ingedrukt om iets te vragen. Een paar veelgestelde vragen krijgen binnen ongeveer een seconde antwoord op basis van de to-do's en meetings die al op je horloge staan, zonder AI-verzoek:

- 'Wat staat er op mijn lijst?': het aantal to-do's in **Voor jou** en de eerste drie.
- 'Wat is het volgende?': de bovenste to-do in **Voor jou**.
- 'Is er iets dringends?': to-do's met een deadline vandaag of een verstreken deadline.
- 'Wat is mijn volgende meeting?': de eerstvolgende meeting binnen 24 uur en het tijdstip.
- 'Voeg … toe aan mijn lijst' of 'Herinner me eraan om …': voegt een to-do toe, net als **To-do toevoegen**.

Het horloge herkent deze vragen in de eigen taal. Tik op een to-do in het antwoord om die te openen, of tik op **Praten** om verder te gaan. Bij alle andere vragen start **Praten** meteen, dus stel je vraag daar opnieuw. Als je dezelfde vragen stelt via **To-do toevoegen**, krijg je antwoord in plaats van dat ze een to-do worden.

## Live praten vanaf je pols

Tik op **Praten** op het hoofdscherm of op de tegel **Praten**, of stel de lang indrukken-assistent een andere vraag om de volledige zijbalkfunctie Praten te starten. Die loopt **Voor jou** punt voor punt door, leest concepten voor en past ze aan, snoozet ze, markeert ze als gedaan, voegt to-do's toe, zoekt personen, projecten, meetings en beloftes op, onthoudt eerdere gesprekken en ondersteunt 'doe het' en 'meld een bug'. Bekijk [Live praten](talk-live.md#on-your-watch).

Als een andere app The Machine opent, wacht Praten totdat je op **Praten** tikt.

Open een to-do op het horloge en tik op **Praten** om alleen over die to-do te praten (maximaal 10 minuten; Praten in de zijbalk duurt maximaal 30 minuten en toont de laatste minuut een aftelling).

Je horloge gebruikt de microfoon en luidspreker, of aangesloten Bluetooth-oordopjes als die beschikbaar zijn. Het geluid wordt via je gekoppelde Android-telefoon gestreamd. Praat erdoorheen om te onderbreken. De microfoon van het horloge staat alleen aan wanneer **Live** actief is en het geluid niet gedempt is. Audio wordt nooit opgeslagen. Een actieve sessie houdt Praten gaande wanneer het scherm uitstaat. Zeg gedag om de sessie te beëindigen.

Als de verbinding met je telefoon even wegvalt, toont het horloge **Opnieuw verbinden…** en hervat het dezelfde Praten-sessie. Als Praten al openstaat op je computer, biedt het horloge **Beëindigen en hier starten** aan.

Versturen met je stem volgt dezelfde regels als op je Machine: het hele concept wordt voorgelezen (ontvangers, Cc, Bcc, onderwerp, bestanden en tekst), alleen een duidelijk ja verstuurt het, **Ongedaan maken** telt af op het horlogescherm en via je stem, en te lange concepten wachten tot je telefoonscherm of computerscherm beschikbaar is.

Het horloge toont geen concepten en markeert ze niet als gelezen. Je kunt concepten zelf lezen op je telefoon of computer.

## To-do's om je pols

Voeg de complicatie **To-do's** aan je wijzerplaat toe om te zien hoeveel to-do's er in **Voor jou** staan. Het aantal is hetzelfde als in de app bij **Voor jou**. Tik erop om de horloge-app te openen. De tegel **To-do's** toont de titels van de drie bovenste to-do's. De horloge-app toont alles in **Voor jou**, in dezelfde volgorde als in de app. Verzoeken vanuit je Fleet en to-do's na de eerste 100 blijven op je telefoon. Onderaan de lijst staat hoeveel het er zijn.

Tik op een to-do om de titel, samenvatting van één regel en deadline te lezen ('Deadline morgen', 'Deadline do'). Tik daarna op **Praten**, **Als gedaan markeren** of **Snoozen**. Op het horloge is geen knop om direct te versturen. Versturen kan alleen na het voorlezen en bevestigen via Praten, of op je telefoon of computer.

Om de batterij te sparen, controleert het horloge niet op vaste tijden op nieuwe to-do's. De telefoon stuurt nieuwe to-do's door wanneer je Machine een update verstuurt, na een actie en elke 15 minuten wanneer er een horloge is gekoppeld, zelfs als de telefoonapp gesloten is. Als de to-do's verouderd zijn, vraagt het openen van de horloge-app, de tegel of de complicatie je telefoon om nieuwe op te halen.

## Meetingnotities opnemen

Tik op **Meeting opnemen** op het horloge of op de tegel **Praten**. Op het scherm staat een herinnering om de mensen in de meeting te vertellen dat de opname aanstaat. De opname begint pas als je op **Opname starten** drukt.

Tijdens de opname toont het horloge een timer, de knoppen **Pauzeren** en **Stoppen**, en een actieve melding op de wijzerplaat. Je kunt maximaal 2 uur opnemen. Met **Pauzeren** zet je de microfoon uit en stopt de timer. Met **Hervatten** ga je verder met dezelfde opname.

De audio wordt in fragmenten van 30 seconden naar je telefoon gestreamd. Je Machine zet die om in tekst, net als bij [Spraakinvoer](voice-input.md), koppelt de opname aan de meeting in je agenda waarmee die overlapt (alleen als er precies één is) en maakt meetingnotities en vervolgto-do's. Als er geen overlappende meeting is, worden de notities opgeslagen als persoonlijke notities.

Als de notities klaar zijn, toont je telefoon **Notities klaar** en zegt je horloge **Notities klaar**. Een to-do met de titel **Notities van je opname van 14:02** (of **Notities van** gevolgd door de naam van de meeting) bevat de volledige samenvatting. Tik op **Notities lezen** om die te openen. Een vervolgstap waar niemand anders mee aan de slag gaat, wordt aan jou toegewezen.

De audio wordt van zowel het horloge als de telefoon verwijderd zodra je Machine bevestigt dat het elk fragment heeft ontvangen. Er gaat niets naar derden buiten de AI-provider die voor je Machine is ingesteld.

## De hele dag luisteren

Dit is een experiment dat standaard uitstaat. Je kunt het zelf inschakelen met `"wear_listen_all_day": true` in de `config.json` van je Machine. De functie is nergens anders beschikbaar. Daarna verschijnt **De hele dag luisteren** op het hoofdscherm van je horloge.

Als de functie luistert, staat **De hele dag luisteren** bovenaan het hoofdscherm, met een rode stip. Ook toont de wijzerplaat het bijbehorende actieve pictogram. Tik één keer om te pauzeren en de microfoon uit te zetten. Met **Stoppen met luisteren** beëindig je de functie.

Het horloge bewaart alleen stemgeluid: geluid met de toonhoogte van iemand die praat, waarbij de toonhoogte verandert zoals bij een stem. Elk spraakfragment, dat stopt na een minuut stilte of na 10 minuten, wordt naar je Machine gestuurd. Een fragment tijdens een meeting in je agenda wordt aan de notities van die meeting toegevoegd.

De overige fragmenten worden stilletjes bewaard als gesprekken. Fragmenten die een paar minuten of minder uit elkaar liggen, worden samengevoegd tot één gesprek met één transcript en één set notities. Ze zijn doorzoekbaar en worden toegevoegd aan je Graph en geheugen, net als je andere bronnen, maar maken geen to-do met de titel 'Notities van je opname' aan. Alleen een echte vervolgstap wordt een to-do, bijvoorbeeld iets wat je hebt beloofd of iemand je heeft gevraagd, met het gesprek als bron.

Stilte, geluiden zoals geritsel, voetstappen of verkeer, een constante brom zoals van een ventilator of koelkast, en korte geluiden verlaten het horloge nooit. Ook fragmenten met maar een beetje stemgeluid en muziek met nauwelijks pauzes, zoals veel popmuziek, blijven op het horloge. Gesprekken op een tv of met zachte muziek op de achtergrond worden bewaard. Gesprekken boven bijna even luide muziek worden soms niet bewaard. Elk fragment wordt van het horloge en de telefoon verwijderd zodra je Machine het heeft ontvangen.

Na een app-update, een herstart van het horloge of als het horloge de app stopt om geheugen te besparen, kan Android een app niet toestaan de microfoon zelf weer aan te zetten. Op de wijzerplaat en in meldingen toont het horloge dan **Luisteren gestopt na een update** of na een herstart. Tik één keer om weer te luisteren. Als je zelf hebt gepauzeerd of gestopt, blijft dat zo en verschijnt er geen melding.

Een open microfoon verbruikt batterij. Daarom neemt het horloge bij stilte alleen steekproeven: elke 5 seconden luistert het een halve seconde, met de microfoon uit en het horloge in slaapstand tussendoor. Zodra het iets hoort dat een stem kan zijn, blijft de microfoon aan tot het spraakfragment eindigt. Daardoor worden meestal de eerste 2 of 3 seconden van een gesprek gemist, soms tot ongeveer 5 seconden. Korte opmerkingen werden toch al niet bewaard.

De microfoon wordt ook automatisch uitgezet als je het horloge afdoet, de bedtijdmodus aanstaat of de theatermodus actief is. Het hoofdscherm toont dan **Niet om je pols: microfoon uit** of **Bedtijd: microfoon uit**. Zodra je het horloge weer omdoet, gaat het luisteren vanzelf verder. Niet elk horloge laat apps weten wanneer het wordt afgedaan.

Om minder data te versturen, verkleint het horloge de audio tot ongeveer een tiende van de oorspronkelijke grootte (met een bijgewerkte telefoonapp). Het verstuurt de audio vervolgens om de paar minuten in batches in plaats van elke 30 seconden, en meteen zodra het horloge wordt opgeladen. Daarom zijn de notities een paar minuten later klaar.

Een tweede experiment, `"listen_richer_notes": true`, maakt de notities uitgebreider. Een fragment wordt alleen gekoppeld aan een meeting waar je naartoe gaat, nooit aan een meeting die je hebt afgewezen, die van een collega op een gedeelde agenda waar je zelf niet in staat, of aan een focusblok. Als die meeting een eigen transcript heeft van Google Meet, Zoom of een andere meetingapp, worden de notities na afloop van de meeting op basis daarvan geschreven.

Onder **Stoppen met luisteren** toont het horloge na 15 minuten het batterijverbruik per uur, gevolgd door het batterijniveau toen het luisteren begon en nu. Tijd aan de oplader telt niet mee. De meting begint opnieuw zodra je het horloge van de oplader haalt. Nadat je stopt, blijft de laatste meting staan. Vertel de mensen om je heen wanneer de functie aanstaat.

## Als je telefoon niet in de buurt is

Als je telefoon niet in de buurt is, toont het horloge **Telefoon niet verbonden**. Live **Praten** heeft je telefoon nodig en start pas opnieuw zodra de verbinding is hersteld. Acties zoals **To-do toevoegen**, **Als gedaan markeren**, **Snoozen** en opgenomen meetingfragmenten blijven privé in de wachtrij op het horloge staan. Ze worden automatisch verstuurd zodra je telefoon weer verbinding maakt. Als je Machine niet bereikbaar is, blijven ze in de wachtrij en wordt het opnieuw geprobeerd.

Een opname die nog niet is verstuurd, wordt nooit automatisch verwijderd. Bij **Meeting opnemen** staat de opname in de lijst met **Nu versturen** en **Weggooien**.

Alles wat in de wachtrij staat, hoort bij de Machine waarop je telefoon was ingelogd toen je het aanmaakte. Als je telefoon nu is ingelogd op een andere Machine, verwijdert het horloge het uit de wachtrij en laat het je dat weten, in plaats van het naar die Machine te sturen.
