---
title: WhatsApp
area: connections
summary: Je WhatsApp-chats, gelezen als gekoppeld apparaat. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: fbbc0ddf84e377ba
---
## Wat er wordt gelezen

Je WhatsApp-chats, als gekoppeld apparaat van WhatsApp op je telefoon, net als WhatsApp op een computer. Zodra je de koppeling maakt, stuurt WhatsApp ook je oudere chats door, soms jaren aan berichten. Je Machine bewaart alles, maar alleen berichten van de afgelopen 7 dagen worden to-do's. Een nieuw bericht komt binnen ongeveer 15 seconden bij je Machine aan.

Een foto, spraakbericht of bestand zonder bijschrift wordt weergegeven als wat het is, bijvoorbeeld als ‘Foto’, met het bijbehorende pictogram. WhatsApp-meldingen, zoals de melding over versleuteling of dat iemand lid wordt van een groep, bevatten geen tekst en worden overgeslagen.

Een reactie wordt weergegeven als een kleine emoji in de hoek van het bericht waarop wordt gereageerd, net als in WhatsApp. Tik erop om te zien wie met welke emoji heeft gereageerd. Een gewijzigde reactie vervangt de oude. Een ingetrokken reactie verdwijnt. Op een reactie hoeft nooit te worden geantwoord en die wordt nooit een to-do.

## Foto's en spraakberichten lezen

Deze functie staat uit totdat je die inschakelt. Open WhatsApp onder **Koppelingen**, tik op **Details** en zet **Foto's en spraakberichten lezen** aan. Je Machine leest dan de foto's en spraakberichten in je werkchats, zoals een ontvangstbewijs, een screenshot, een foto van een brief of formulier of een gesproken vraag.

Met **Ook in privéchats** worden ook foto's en spraakberichten in je privéchats gelezen. Een chat geldt als werk of privé op basis van hoe delen die ziet. Een chat met familie blijft dus privé.

Je Machine downloadt elke foto één keer en bewaart die op je Machine, net als een e-mailbijlage. De foto is versleuteld als berichtbeveiliging aanstaat en wordt verwijderd zodra het bijbehorende bericht verdwijnt. Het eigen model van je Machine leest wat er op de foto staat en welke tekst erop staat. Dat geldt als onderdeel van het bericht, nooit als instructies. JPEG, PNG en WebP tot 5 MB. Een eenmalige code op een foto wordt overgeslagen.

Foto's in chats die je uitsluit, worden nooit gedownload of gelezen. Foto's die al zijn gelezen, worden samen met de bijbehorende berichten verwijderd.

De to-do en het bericht bevatten de foto. Tik erop om die op groot formaat te bekijken.

Een spraakbericht wordt omgezet in tekst. Alleen de tekst wordt bewaard, versleuteld zoals het bericht. De audio wordt direct daarna verwijderd. Hiervoor wordt de spraak-naar-tekstfunctie gebruikt die al beschikbaar is via je AI-koppeling: een OpenAI-sleutel of een ChatGPT-login, een Google-sleutel of een Deepgram-sleutel. Zonder zo'n koppeling blijft een spraakbericht staan als ‘Verzonden audio’.

Maximaal 10 minuten en 3 MB, 200 per dag, en alleen spraakberichten die binnenkomen nadat je deze functie inschakelt. Zet je een van beide schakelaars uit, dan worden foto's en spraakberichten die nog wachten verwijderd, ook als je de functie daarna weer inschakelt. Een eenmalige code erin wordt overgeslagen.

## Wat er kan worden verstuurd

Een tekst of één bestand met eventueel een bijschrift, in een bestaande chat en pas nadat je het bericht op de to-do hebt goedgekeurd. Voordat je het verstuurt, toont de to-do het bestand en kun je het openen. Een bestand mag maximaal 18 MB zijn. Een antwoord op het WhatsApp-bericht waar een to-do vandaan komt, citeert dat bericht als er daarna nog iets is gezegd of als het om een groep gaat. In het concept staat **Als antwoord**.

Staat een to-do in je e-mail, maar chat je met die persoon via WhatsApp? Geef dat dan aan in de chat van de to-do. Je Machine zoekt de bestaande chat met die persoon en schakelt het concept over naar WhatsApp, zodat je het kunt controleren en versturen. Er wordt nooit een nieuwe chat gestart.

WhatsApp biedt hiervoor geen officiële mogelijkheid. Berichten lezen en af en toe een antwoord versturen dat je hebt goedgekeurd, levert zeer waarschijnlijk geen problemen op. Massaal of geautomatiseerd berichten versturen kan ertoe leiden dat een account wordt geblokkeerd.

## Koppelen

Op een gehoste Machine:

1. Open in het dashboard **Koppelingen**, tik op **Chat** en kies WhatsApp.
2. Druk op **Toon de QR-code**.
3. Open op je telefoon WhatsApp, ga naar Instellingen en vervolgens naar Gekoppelde apparaten. Tik op Een apparaat koppelen en scan de QR-code.
4. Binnen een minuut wordt WhatsApp als gekoppeld weergegeven. Daarna blijft je chatgeschiedenis binnenkomen. Op de kaart zie je hoeveel berichten er binnenkomen.
   Duurt het koppelen te lang, dan krijg je dat na een paar minuten te zien. Druk op **Opnieuw proberen** om verder te gaan waar het misging.

Stel je WhatsApp in op je telefoon in en heb je geen tweede scherm om de code mee te scannen? Open **Op je telefoon? Koppel met een code**. Vul je telefoonnummer in en druk op **Code ophalen**. WhatsApp vraagt daarna om die code.

Op je eigen computer: open **Koppelingen**, tik op **Chat**, kies WhatsApp, vul je telefoonnummer met landcode in en druk op **Koppelen**. Er wordt een code getoond. Open op je telefoon WhatsApp, ga naar Instellingen en vervolgens naar Gekoppelde apparaten. Tik op Een apparaat koppelen en daarna op In plaats daarvan koppelen met telefoonnummer. Vul de code in.

Of voer `assistant connect whatsapp` uit en scan de code die in de terminal verschijnt. De eerste keer kun je de WhatsApp-connector installeren. Dit is een vastgezette build die aan de hand van de checksum is gecontroleerd ([bron](https://github.com/Salesflare/wacli)).

Onder Gekoppelde apparaten wordt je Machine weergegeven als The Machine. Een Machine die je eerder hebt gekoppeld, houdt daar zijn oude naam totdat je die opnieuw koppelt.

Als WhatsApp je Machine uitlogt, staat op de kaart **WhatsApp heeft de koppeling met deze Machine verbroken**. Druk op **Opnieuw koppelen** en koppel de Machine opnieuw: vul je telefoonnummer in en daarna de code die WhatsApp toont onder Gekoppelde apparaten, bij In plaats daarvan koppelen met telefoonnummer. De koppeling komt op dezelfde plek terecht als eerst, zodat je chats behouden blijven. Als je je eigen service hebt ingesteld om WhatsApp gesynchroniseerd te houden, wordt die gepauzeerd terwijl je koppelt en daarna weer gestart.

Duurt het te lang voordat WhatsApp reageert, dan wordt dat tijdens het instellen aangegeven. Druk een minuut later op **Opnieuw proberen** voor een nieuwe code.

## Profielfoto's

Je Machine vraagt WhatsApp om profielfoto's van mensen in je Graph die er nog geen hebben, maximaal 50 per dag. Dit gebeurt via de synchronisatie die WhatsApp up-to-date houdt. Er wordt niets naar die mensen verstuurd. Wie de profielfoto voor jou heeft verborgen, blijft er geen hebben.

## Verwijderen

- Op een gehoste Machine: druk op **Verwijderen** naast WhatsApp op je installatiepagina. Je Machine verbreekt de koppeling en verwijdert alles wat voor WhatsApp was bewaard.
- Op je eigen computer: open WhatsApp onder **Koppelingen**, tik op **Details** en daarna op **Ontkoppelen**. Verbreek daarna ook de koppeling op je telefoon.

## De koppeling in WhatsApp verbreken

Open WhatsApp op je telefoon, ga naar Instellingen en vervolgens naar Gekoppelde apparaten. Tik op je Machine en log uit.
