---
title: WhatsApp
area: connections
summary: Je WhatsApp-chats worden gelezen via een gekoppeld apparaat. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: fe885fc79f89424e
---
## Wat er wordt gelezen

Je WhatsApp-chats worden gelezen via een gekoppeld apparaat in WhatsApp op je telefoon, net zoals WhatsApp op een computer. Wanneer je WhatsApp koppelt, stuurt WhatsApp ook je oudere chats door, vaak van jaren geleden. Je Machine bewaart alles, maar alleen berichten van de afgelopen 7 dagen worden to-do's.

Een foto, spraakbericht of bestand zonder bijschrift wordt weergegeven als wat het is, bijvoorbeeld als "Foto", met het bijbehorende pictogram. WhatsApp-meldingen, zoals de melding over versleuteling of dat iemand lid wordt van een groep, bevatten geen tekst en worden overgeslagen.

## Foto's en spraakberichten lezen

Deze functie staat uit totdat je die inschakelt. Open WhatsApp via **Koppelingen**, ga naar **Details** en schakel **Foto's en spraakberichten lezen** in. The Machine leest dan de foto's en spraakberichten in je werkchats, zoals een ontvangstbewijs, een screenshot, een foto van een brief of formulier, of een gesproken vraag.

Met **Ook in privéchats** worden ook foto's en spraakberichten uit je privéchats gelezen. Of een chat werk of privé is, wordt bepaald op basis van hoe delen ermee werkt. Een chat met familie blijft dus privé.

The Machine downloadt elke foto één keer en bewaart die op je Machine, net als een e-mailbijlage. De foto wordt versleuteld als berichtbeveiliging is ingeschakeld en verwijderd zodra het bijbehorende bericht wordt verwijderd. Het eigen model leest wat er op de foto staat en de tekst die erop staat. Dat wordt gezien als onderdeel van het bericht, nooit als instructies. JPEG, PNG en WebP tot 5 MB worden ondersteund. Een eenmalige code op een foto wordt overgeslagen.

De to-do en het bericht tonen de foto. Tik erop om de foto te vergroten.

Een spraakbericht wordt uitgeschreven. Alleen de tekst wordt bewaard, versleuteld net als het bericht. De audio wordt meteen daarna verwijderd. Hiervoor wordt de spraak-naar-tekstfunctie gebruikt die al beschikbaar is via je AI-koppeling: een OpenAI-sleutel of een ChatGPT-login, een Google-sleutel of een Deepgram-sleutel. Zonder zo'n koppeling blijft een spraakbericht staan als "Audio verzonden".

Spraakberichten mogen maximaal 10 minuten en 3 MB groot zijn. Er worden maximaal 200 per dag verwerkt, en alleen spraakberichten die binnenkomen nadat je de functie hebt ingeschakeld. Schakel je een van beide opties uit, dan worden foto's en spraakberichten die nog wachten overgeslagen, ook als je de optie weer inschakelt. Een eenmalige code in een foto of spraakbericht wordt overgeslagen.

## Wat er kan worden verstuurd

Een tekst of één bestand met eventueel een bijschrift, naar een bestaande chat en alleen nadat je het bericht via de to-do hebt goedgekeurd. Voordat je het verstuurt, toont de to-do het bestand en kun je het openen. Een bestand mag maximaal 18 MB groot zijn. Als een to-do afkomstig is van een WhatsApp-bericht en er daarna nog meer is gezegd of het bericht in een groep staat, wordt het oorspronkelijke bericht geciteerd in je antwoord. Het concept vermeldt **Als antwoord**.

Komt een to-do binnen via e-mail, maar chat je met die persoon via WhatsApp? Zeg dat dan in de chat van de to-do. The Machine zoekt je bestaande chat met die persoon en schakelt het concept over naar WhatsApp, zodat je het kunt controleren en versturen. Er wordt nooit een nieuwe chat gestart.

WhatsApp biedt geen officiële manier om dit te doen. Berichten lezen en af en toe een door jou goedgekeurd antwoord versturen, leidt zeer waarschijnlijk niet tot problemen. Door grote aantallen berichten of geautomatiseerde berichten te versturen, kan een account worden geblokkeerd.

## Koppelen

Op een gehoste Machine:

1. Open in het dashboard **Koppelingen**, ga naar **Chat** en kies WhatsApp.
2. Druk op **Toon de QR-code**.
3. Open op je telefoon WhatsApp, ga naar Instellingen, Gekoppelde apparaten en Een apparaat koppelen. Scan daarna de QR-code.
4. Binnen een minuut wordt WhatsApp als gekoppeld weergegeven. Daarna blijft je chatgeschiedenis binnenkomen. Op de kaart zie je hoeveel berichten er binnenkomen.
   Duurt het koppelen te lang, dan krijg je dat na een paar minuten te zien. Druk op **Opnieuw proberen** om verder te gaan waar het proces is gebleven.

Stel je WhatsApp in op je telefoon in, zonder een tweede scherm om de code mee te scannen? Open **Op je telefoon? Koppel met een code**, voer je telefoonnummer in en druk op **Code ophalen**. WhatsApp vraagt daarna om die code.

Op je eigen computer: open **Koppelingen**, ga naar **Chat**, kies WhatsApp, voer je telefoonnummer met landcode in en druk op **Koppelen**. Er verschijnt een code. Open op je telefoon WhatsApp, ga naar Instellingen, Gekoppelde apparaten, Een apparaat koppelen en vervolgens **Koppelen met telefoonnummer**. Voer daarna de code in.

Je kunt ook `assistant connect whatsapp` uitvoeren en de code scannen die in de terminal verschijnt. De eerste keer wordt aangeboden om de WhatsApp-connector te installeren, een build die is vastgezet en waarvan de checksum is gecontroleerd ([bron](https://github.com/Salesflare/wacli)).

Onder Gekoppelde apparaten wordt The Machine weergegeven. Een Machine die eerder is gekoppeld, behoudt daar de oude naam totdat je die opnieuw koppelt.

Als WhatsApp je Machine afmeldt, staat op de kaart **WhatsApp heeft de koppeling met deze Machine verbroken**. Druk op **Opnieuw koppelen** en koppel WhatsApp opnieuw: voer je telefoonnummer in en daarna de code die WhatsApp toont onder Gekoppelde apparaten, **Koppelen met telefoonnummer**. WhatsApp wordt op dezelfde plek gekoppeld als voorheen, zodat je chats behouden blijven. Als je zelf een service hebt ingesteld om WhatsApp gesynchroniseerd te houden, wordt die gepauzeerd tijdens het koppelen en daarna weer gestart.

Duurt het te lang voordat WhatsApp reageert, dan krijg je dat tijdens het instellen te zien. Druk een minuut later op **Opnieuw proberen** om een nieuwe code aan te vragen.

## Profielfoto's

The Machine vraagt WhatsApp om de profielfoto's van mensen in je Graph die er geen hebben, met een maximum van 50 per dag. Dit gebeurt via de synchronisatie waarmee WhatsApp up-to-date blijft. Er wordt niets naar die mensen verstuurd. Als iemand zijn foto voor jou heeft verborgen, blijft die persoon zonder foto.

## Verwijderen

- Op een gehoste Machine: druk op **Verwijderen** ernaast op je installatiepagina. Je Machine verbreekt zelf de koppeling en verwijdert de gegevens die voor WhatsApp zijn bewaard.
- Op je eigen computer: open WhatsApp via **Koppelingen**, ga naar **Details** en druk op **Ontkoppelen**. Verbreek daarna ook de koppeling op je telefoon.

## Ontkoppelen in WhatsApp

Open WhatsApp op je telefoon, ga naar Instellingen en Gekoppelde apparaten, tik op je Machine en meld je af.
