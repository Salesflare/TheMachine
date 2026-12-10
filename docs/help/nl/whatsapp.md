---
title: WhatsApp
area: connections
summary: Je WhatsApp-chats, gelezen als gekoppeld apparaat. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: a0c1871aa01c8062
---
## Wat wordt gelezen

Je WhatsApp-chats worden gelezen via een gekoppeld apparaat van WhatsApp op je telefoon, net als WhatsApp op een computer. Wanneer je de koppeling maakt, stuurt WhatsApp ook je oudere chats door, soms van jaren geleden. Je Machine bewaart alles, maar alleen berichten van de afgelopen 7 dagen worden to-do's. Een nieuw bericht staat binnen ongeveer 15 seconden op je Machine.

Een foto, spraakbericht of bestand zonder bijschrift wordt weergegeven als wat het is, bijvoorbeeld "Foto", met het bijbehorende pictogram. WhatsApp-meldingen, zoals de melding over versleuteling of dat iemand lid wordt van een groep, bevatten geen tekst en worden overgeslagen.

Een reactie wordt weergegeven als een kleine emoji in de hoek van het bericht waarop die reageert, net als in WhatsApp. Tik erop om te zien wie waarop heeft gereageerd. Een gewijzigde reactie vervangt de oude, en een ingetrokken reactie verdwijnt. Een reactie vraagt nooit om een antwoord en wordt nooit een to-do.

Oproepen worden weergegeven in de chat waarin ze plaatsvonden, net als in WhatsApp: "Spraakoproep · 19 sec", "Gemiste spraakoproep" in oranje of "Spraakoproep · Geen antwoord" bij een oproep die je zelf hebt gedaan. Een oproep wordt nooit een to-do en er is geen belknop.

## Foto's en spraakberichten lezen

Deze functie staat uit totdat je die inschakelt. Open WhatsApp onder **Koppelingen**, ga naar **Details** en schakel **Foto's en spraakberichten lezen** in. The Machine leest dan foto's en spraakberichten in je werkchats, zoals een ontvangstbewijs, een screenshot, een foto van een brief of formulier, of een gesproken vraag.

Met **Ook in privéchats** worden ook foto's en spraakberichten in je privéchats gelezen. Een chat wordt als werk of privé gezien op basis van hoe die wordt gedeeld. Een chat met familie blijft dus privé.

The Machine downloadt elke foto één keer en bewaart die op je Machine, net als een e-mailbijlage: versleuteld wanneer berichtbeveiliging aanstaat en verwijderd zodra het bijbehorende bericht verdwijnt. Het eigen model leest wat er op de foto staat en de tekst erop. Dat geldt als onderdeel van het bericht, nooit als instructies. JPEG, PNG en WebP tot 5 MB worden ondersteund. Een eenmalige code op een foto wordt overgeslagen.

Foto's in chats die je overslaat, worden nooit gedownload of gelezen. Foto's die al zijn gelezen, verdwijnen samen met hun berichten.

De to-do en het bericht tonen de foto. Tik erop om die vergroot te bekijken.

Een spraakbericht wordt uitgeschreven. Alleen de tekst wordt bewaard, versleuteld zoals het bericht. De audio wordt meteen verwijderd. Hiervoor wordt de spraak-naar-tekstfunctie gebruikt die je AI-koppeling al biedt: een OpenAI-sleutel of ChatGPT-login, een Google-sleutel of een Deepgram-sleutel. Zonder zo'n koppeling blijft een spraakbericht staan als "Verzonden audio".

Spraakberichten zijn maximaal 10 minuten en 3 MB, met een limiet van 200 per dag. Alleen spraakberichten die binnenkomen nadat je deze functie hebt ingeschakeld, worden gelezen. Schakel een van beide opties uit en foto's en spraakberichten die nog in behandeling zijn, worden verwijderd, ook als je de optie daarna weer inschakelt. Een eenmalige code in een foto of spraakbericht wordt overgeslagen.

## Wat kan worden verstuurd

Een tekst of één bestand met eventueel een bijschrift, naar een bestaande chat en pas nadat je het bericht via de to-do hebt goedgekeurd. Voordat je het verstuurt, toont de to-do het bestand en kun je het openen. Een bestand mag maximaal 18 MB zijn. Als er na het WhatsApp-bericht waarop een to-do is gebaseerd nog meer is gezegd, of als het om een groep gaat, bevat een antwoord op dat bericht een citaat. In het concept staat dan **Als antwoord**.

Komt een to-do binnen via e-mail, maar chat je met die persoon via WhatsApp? Zeg dat dan in de chat van de to-do. The Machine zoekt je bestaande chat met die persoon en schakelt het concept om naar WhatsApp, zodat je het kunt controleren en versturen. Er wordt nooit een nieuwe chat gestart.

WhatsApp biedt geen officiële manier om dit te doen. Lezen en af en toe een antwoord versturen dat je hebt goedgekeurd, leidt zeer waarschijnlijk niet tot problemen. Bij massaal of automatisch versturen kan een account worden geblokkeerd.

## Koppelen

Op een gehoste Machine:

1. Open **Koppelingen** in het dashboard, ga naar **Chat** en kies WhatsApp.
2. Druk op **Toon de QR-code**.
3. Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten, Een apparaat koppelen en scan de QR-code.
4. WhatsApp wordt binnen een minuut als gekoppeld weergegeven. Daarna blijft je chatgeschiedenis binnenkomen. Op de kaart zie je hoeveel berichten er zijn binnengekomen.
   Duurt het koppelen te lang, dan krijg je na een paar minuten een melding. Druk op **Opnieuw proberen** om verder te gaan waar je was gebleven.

Stel je alles in op je telefoon en heb je geen tweede scherm om de code mee te scannen? Open **Op je telefoon? Koppel met een code**, voer je nummer in en druk op **Code ophalen**. WhatsApp vraagt daarna om die code.

Op je eigen computer: open **Koppelingen**, ga naar **Chat**, kies WhatsApp, voer je telefoonnummer met landcode in en druk op **Koppelen**. Er verschijnt een code. Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten, Een apparaat koppelen en vervolgens **Koppelen met telefoonnummer**. Voer de code in.

Je kunt ook `assistant connect whatsapp` uitvoeren en de code scannen die in de terminal verschijnt. De eerste keer wordt aangeboden om de WhatsApp-connector te installeren, een vastgezette versie die aan de hand van de checksum is gecontroleerd ([bron](https://github.com/Salesflare/wacli)).

Onder Gekoppelde apparaten wordt The Machine weergegeven. Een Machine die al eerder was gekoppeld, houdt daar zijn oude naam totdat je die opnieuw koppelt.

Als WhatsApp je Machine uitlogt, staat op de kaart **WhatsApp heeft de koppeling met deze Machine verbroken**. Druk op **Opnieuw koppelen** en koppel de Machine opnieuw: voer je telefoonnummer in en daarna de code die WhatsApp toont bij Gekoppelde apparaten, **Koppelen met telefoonnummer**. De Machine wordt opnieuw op dezelfde plek gekoppeld, zodat je chats behouden blijven. Als je zelf een service hebt ingesteld om WhatsApp gesynchroniseerd te houden, wordt die tijdens het koppelen gepauzeerd en daarna weer gestart.

Duurt het te lang voordat WhatsApp reageert, dan krijg je dat te zien tijdens het instellen. Druk een minuut later op **Opnieuw proberen** voor een nieuwe code.

## Afbeeldingen

Je WhatsApp-synchronisatie zoekt afbeeldingen op voor mensen in je Graph en actieve groepen, met een totaal van maximaal 50 per dag. Afbeeldingen blijven op je Machine staan. In het Postvak IN, de gesprekskop en de gespreksinformatie wordt de afbeelding van een groep weergegeven als WhatsApp die beschikbaar maakt. Anders worden de initialen van de groep getoond. Er wordt niets naar de persoon of groep verstuurd.

## Verwijderen

- Op een gehoste Machine: druk op **Verwijderen** naast WhatsApp op je installatiepagina. Je Machine verbreekt de koppeling en verwijdert alles wat voor WhatsApp is bewaard.
- Op je eigen computer: open **Koppelingen**, ga naar WhatsApp en vervolgens **Details**, en druk op **Ontkoppelen**. Verbreek daarna ook de koppeling op je telefoon.

## De koppeling in WhatsApp verbreken

Open WhatsApp op je telefoon, ga naar Instellingen en Gekoppelde apparaten, tik op je Machine en log uit.
