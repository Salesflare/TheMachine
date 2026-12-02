---
title: WhatsApp
area: connections
summary: Je WhatsApp-chats, ingelezen als gekoppeld apparaat. Berichten worden alleen verstuurd nadat je ze hebt goedgekeurd.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: ea1b918ba5a97a62
---
## Wat er wordt ingelezen

Je WhatsApp-chats worden ingelezen via WhatsApp op je telefoon, zoals WhatsApp op een computer. Als je WhatsApp koppelt, stuurt WhatsApp ook je oudere chats door, soms van jaren geleden. Je Machine bewaart alles, maar alleen berichten van de afgelopen 7 dagen worden to-do's.

Een foto, spraakbericht of bestand zonder bijschrift wordt weergegeven als wat het is, bijvoorbeeld "Foto", met het bijbehorende pictogram. Berichten van WhatsApp zelf, zoals de melding over versleuteling of dat iemand lid wordt van een groep, bevatten geen tekst en worden overgeslagen.

## Foto's en spraakberichten lezen

Deze functie staat uit totdat je die inschakelt. Open WhatsApp in **Koppelingen**, tik op **Details** en zet **Foto's en spraakberichten lezen** aan. The Machine leest dan foto's en spraakberichten in je werkchats, zoals een ontvangstbewijs, een screenshot, een foto van een brief of formulier, of een gesproken vraag.

Met **Ook in privéchats** leest The Machine ook foto's en spraakberichten in je privéchats. Of een chat werk of privé is, wordt bepaald door hoe delen die chat ziet. Een chat met familie blijft dus privé.

The Machine downloadt elke foto één keer en bewaart die op je Machine, net als een e-mailbijlage. De foto wordt versleuteld als berichtbeveiliging aanstaat en verwijderd zodra het bericht verdwijnt. Het eigen model leest wat er op de foto staat en welke tekst erop staat. Dat geldt als onderdeel van het bericht, nooit als instructie. JPEG, PNG en WebP tot 5 MB. Een eenmalige code op een foto wordt overgeslagen.

Foto's in chats die je uitsluit, worden nooit gedownload of gelezen. Foto's die al zijn gelezen, worden samen met hun berichten verwijderd.

De to-do en het bericht tonen de foto. Tik erop om die groot te bekijken.

Een spraakbericht wordt uitgeschreven en alleen de tekst wordt bewaard, versleuteld zoals het bericht. De audio wordt meteen daarna verwijderd. Hiervoor wordt de spraak-naar-tekstfunctie gebruikt die je AI-koppeling al heeft: een OpenAI-sleutel of ChatGPT-login, een Google-sleutel of een Deepgram-sleutel. Zonder zo'n koppeling blijft een spraakbericht staan als "Audio verstuurd".

Maximaal 10 minuten en 3 MB, en 200 per dag. Alleen spraakberichten die binnenkomen nadat je de functie hebt ingeschakeld, worden verwerkt. Zet je een van de schakelaars uit, dan worden foto's en spraakberichten die nog wachten verwijderd, ook als je de functie weer inschakelt. Een eenmalige code in een spraakbericht wordt overgeslagen.

## Wat er kan worden verstuurd

Een tekst of één bestand met eventueel een bijschrift, naar een bestaande chat en alleen nadat je het bericht hebt goedgekeurd via de to-do. Voordat je het verstuurt, toont de to-do het bestand en kun je het openen. Een bestand mag maximaal 18 MB zijn. Als er na het WhatsApp-bericht waarop een to-do is gebaseerd nog meer is gezegd, of als het bericht in een groep is verstuurd, bevat een antwoord daarop een citaat van dat bericht. In het concept staat dan **Als antwoord**.

Staat een to-do in je e-mail, maar chat je met die persoon via WhatsApp? Vertel dat dan in de chat van de to-do. The Machine zoekt de bestaande chat met die persoon en schakelt het concept om naar WhatsApp, zodat je het kunt controleren en versturen. Er wordt nooit een nieuwe chat gestart.

WhatsApp biedt hiervoor geen officiële mogelijkheid. Berichten lezen en af en toe een door jou goedgekeurd antwoord versturen leidt zeer waarschijnlijk niet tot problemen. Door grote aantallen berichten of automatisch versturen kan een account worden geblokkeerd.

## Koppelen

Op een gehoste Machine:

1. Open in het dashboard **Koppelingen**, daarna **Chat**, en kies WhatsApp.
2. Tik op **Toon de QR-code**.
3. Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten, Een apparaat koppelen en scan de QR-code.
4. WhatsApp wordt binnen een minuut als gekoppeld weergegeven. Daarna blijft je chatgeschiedenis binnenkomen. De kaart houdt bij hoeveel berichten er binnenkomen.
   Duurt het koppelen te lang, dan krijg je daar na een paar minuten een melding van. Tik op **Opnieuw proberen** om verder te gaan waar het misging.

Stel je WhatsApp in op je telefoon in en heb je geen tweede scherm om de code mee te scannen? Open **Op je telefoon? Koppel met een code**, voer je telefoonnummer in en tik op **Code ophalen**. WhatsApp vraagt daarna om die code.

Op je eigen computer: open **Koppelingen**, daarna **Chat**, kies WhatsApp, voer je telefoonnummer met landcode in en tik op **Koppelen**. Er verschijnt een code. Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten, Een apparaat koppelen, kies **Koppelen met telefoonnummer** en voer de code in.

Of voer `assistant connect whatsapp` uit en scan de code die in de terminal verschijnt. De eerste keer kun je de WhatsApp-connector installeren. Dit is een vastgezette build die aan de hand van de checksum is gecontroleerd ([bron](https://github.com/Salesflare/wacli)).

Bij Gekoppelde apparaten wordt The Machine weergegeven. Een Machine die eerder is gekoppeld, houdt daar de oude naam totdat je die opnieuw koppelt.

Als WhatsApp je Machine afmeldt, staat op de kaart **WhatsApp heeft de koppeling met deze Machine verbroken**. Tik op **Opnieuw koppelen** en koppel WhatsApp opnieuw: voer je telefoonnummer in en daarna de code die WhatsApp toont bij Gekoppelde apparaten, **Koppelen met telefoonnummer**. De koppeling komt op dezelfde plek als voorheen, zodat je chats behouden blijven. Als je zelf een dienst hebt ingesteld om WhatsApp gesynchroniseerd te houden, wordt die gepauzeerd tijdens het koppelen en daarna weer gestart.

Duurt het te lang voordat WhatsApp reageert, dan meldt de installatie dat. Tik een minuut later op **Opnieuw proberen** voor een nieuwe code.

## Profielfoto's

The Machine vraagt WhatsApp om de profielfoto's van mensen in je Graph die er nog geen hebben. Dit gebeurt via de synchronisatie waarmee WhatsApp wordt bijgewerkt, met maximaal 50 foto's per dag. Er wordt niets naar die mensen verstuurd. Als iemand zijn foto voor jou heeft verborgen, blijft die persoon er geen hebben.

## Verwijderen

- Op een gehoste Machine: tik op **Verwijderen** ernaast op je installatiepagina. Je Machine verbreekt de koppeling en verwijdert alles wat voor WhatsApp is bewaard.
- Op je eigen computer: open WhatsApp in **Koppelingen**, tik op **Details** en daarna op **Ontkoppelen**. Verbreek daarna ook de koppeling op je telefoon.

## De koppeling verbreken in WhatsApp

Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten, tik op je Machine en log uit.
