---
title: WhatsApp
area: connections
summary: Je WhatsApp-chats, gelezen als gekoppeld apparaat. Antwoorden worden pas verstuurd nadat je ze goedkeurt.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: bf29edf282ea292c
---
## Wat wordt gelezen

Je WhatsApp-chats worden gelezen als gekoppeld apparaat van WhatsApp op je telefoon, net als WhatsApp op een computer. Als je WhatsApp koppelt, stuurt WhatsApp ook je oudere chats door, soms van jaren terug. Je Machine bewaart alles, maar alleen berichten van de afgelopen 7 dagen worden to-do's. Een nieuw bericht staat binnen ongeveer 15 seconden op je Machine.

Een foto, spraakbericht of bestand zonder bijschrift wordt weergegeven als wat het is, bijvoorbeeld als "Foto" met het bijbehorende pictogram. WhatsApp-meldingen zelf, zoals de melding over versleuteling of dat iemand lid wordt van een groep, bevatten geen tekst en worden weggelaten.

## Foto's en spraakberichten lezen

Deze functie staat uit totdat je die inschakelt. Open WhatsApp onder **Koppelingen**, tik op **Details** en schakel **Foto's en spraakberichten lezen** in. The Machine leest dan de foto's en spraakberichten in je werkchats, zoals een ontvangstbewijs, een screenshot, een foto van een brief of formulier, of een gesproken vraag.

Met **Ook in privéchats** worden ook foto's en spraakberichten in je privéchats gelezen. Of een chat werk of privé is, wordt bepaald door hoe delen de chat ziet. Een chat met familie blijft dus privé.

The Machine downloadt elke foto één keer en bewaart die op je Machine, net als een e-mailbijlage: versleuteld als berichtbeveiliging aanstaat en verwijderd zodra het bijbehorende bericht wordt verwijderd. Het eigen model leest wat er op de foto staat en de tekst erop. Dat geldt als onderdeel van het bericht, nooit als instructie. JPEG, PNG en WebP tot 5 MB. Een eenmalige code op een foto wordt weggelaten.

Foto's in chats die je uitsluit, worden nooit gedownload of gelezen. Foto's die al zijn gelezen, worden samen met hun berichten verwijderd.

De to-do en het bericht tonen de foto. Tik erop om de foto groter te bekijken.

Een spraakbericht wordt omgezet naar tekst. Alleen die tekst wordt bewaard, versleuteld zoals het bericht. De audio wordt meteen verwijderd. Hiervoor wordt de spraak-naar-tekstfunctie gebruikt die al beschikbaar is via je AI-koppeling: een OpenAI-sleutel of een ChatGPT-login, een Google-sleutel of een Deepgram-sleutel. Zonder zo'n koppeling blijft een spraakbericht staan als "Verzonden audio".

Maximaal 10 minuten en 3 MB, en 200 per dag. Alleen spraakberichten die binnenkomen nadat je de functie hebt ingeschakeld, worden verwerkt. Schakel een van de schakelaars uit en foto's en spraakberichten die nog wachten, worden verwijderd, ook als je de functie daarna weer inschakelt. Een eenmalige code in een foto of spraakbericht wordt weggelaten.

## Wat kan worden verstuurd

Een tekst of één bestand met eventueel een bijschrift, naar een bestaande chat en pas nadat je het bericht in de to-do hebt goedgekeurd. Voordat je iets verstuurt, toont de to-do het bestand en kun je het openen. Een bestand mag maximaal 18 MB zijn. Een antwoord op het WhatsApp-bericht waar een to-do vandaan komt, citeert dat bericht als er daarna meer is gezegd of als het om een groepschat gaat. Het concept vermeldt **Als antwoord**.

Komt een to-do binnen via e-mail, maar praat je met die persoon via WhatsApp? Zeg dat dan in de chat van de to-do. The Machine zoekt je bestaande chat met die persoon en schakelt het concept over naar WhatsApp, zodat je het kunt bekijken en versturen. Er wordt nooit een nieuwe chat gestart.

WhatsApp biedt hiervoor geen officiële mogelijkheid. Lezen en af en toe een antwoord versturen dat je hebt goedgekeurd, levert zeer waarschijnlijk geen problemen op. Met massaal of geautomatiseerd versturen kan een account worden geblokkeerd.

## Koppelen

Op een gehoste Machine:

1. Open in het dashboard **Koppelingen**, ga naar **Chat** en kies WhatsApp.
2. Tik op **Toon de QR-code**.
3. Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten en Een apparaat koppelen. Scan de QR-code.
4. Binnen een minuut wordt weergegeven dat WhatsApp is gekoppeld. Daarna blijft je chatgeschiedenis binnenkomen. Op de kaart zie je hoeveel berichten er binnenkomen.
   Duurt het koppelen te lang, dan krijg je dat na een paar minuten te zien. Tik op **Opnieuw proberen** om verder te gaan waar je was gebleven.

Stel je alles in op je telefoon, zonder tweede scherm om de code te scannen? Open **Op je telefoon? Koppel met een code**, voer je telefoonnummer in en tik op **Code ophalen**. WhatsApp vraagt daarna om die code.

Op je eigen computer: open **Koppelingen**, ga naar **Chat** en kies WhatsApp. Voer je telefoonnummer met landcode in en tik op **Koppelen**. Er wordt een code getoond. Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten, Een apparaat koppelen en vervolgens **In plaats daarvan koppelen met telefoonnummer**. Voer de code in.

Of voer `assistant connect whatsapp` uit en scan de code die in de terminal verschijnt. De eerste keer wordt aangeboden om de WhatsApp-connector te installeren, een vastgezette build die aan de hand van de checksum is gecontroleerd ([bron](https://github.com/Salesflare/wacli)).

Onder Gekoppelde apparaten wordt The Machine weergegeven. Een Machine die al gekoppeld was, behoudt daar de oude naam totdat je die opnieuw koppelt.

Als WhatsApp je Machine uitlogt, staat op de kaart **WhatsApp heeft de koppeling met deze Machine verbroken**. Tik op **Opnieuw koppelen** en koppel de Machine opnieuw: voer je telefoonnummer in en voer de code in die WhatsApp toont onder Gekoppelde apparaten, **In plaats daarvan koppelen met telefoonnummer**. De koppeling wordt op dezelfde plek als voorheen gemaakt, dus je chats blijven behouden. Als je je eigen service hebt ingesteld om WhatsApp gesynchroniseerd te houden, wordt die gepauzeerd tijdens het koppelen en daarna weer gestart.

Duurt het te lang voordat WhatsApp reageert, dan krijg je dat tijdens het instellen te zien. Tik een minuut later op **Opnieuw proberen** om een nieuwe code te krijgen.

## Profielfoto's

The Machine vraagt WhatsApp om profielfoto's van mensen in je Graph die er nog geen hebben, maximaal 50 per dag. Dat gebeurt via de synchronisatie waarmee WhatsApp wordt bijgewerkt. Er wordt niets naar die mensen verstuurd. Als iemand zijn of haar foto voor jou verbergt, blijft diegene zonder foto.

## Verwijderen

- Op een gehoste Machine: tik op **Verwijderen** ernaast op je installatiepagina. Je Machine verbreekt zelf de koppeling en verwijdert alles wat voor WhatsApp was bewaard.
- Op je eigen computer: open WhatsApp onder **Koppelingen**, tik op **Details** en vervolgens op **Ontkoppelen**. Verbreek daarna ook de koppeling op je telefoon.

## De koppeling in WhatsApp verbreken

Open WhatsApp op je telefoon, ga naar Instellingen en Gekoppelde apparaten. Tik op je Machine en log uit.
