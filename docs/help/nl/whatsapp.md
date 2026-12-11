---
title: WhatsApp
area: connections
summary: Je WhatsApp-chats, gelezen via een gekoppeld apparaat. Er wordt pas geantwoord nadat je dat hebt goedgekeurd.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 7d84c2c914ba7be6
---
## Wat wordt gelezen

Je WhatsApp-chats, via een gekoppeld apparaat van WhatsApp op je telefoon, net als WhatsApp op een computer. Als je de koppeling maakt, stuurt WhatsApp ook je oudere chats door, vaak van jaren terug. Je Machine bewaart alles, maar alleen berichten van de afgelopen 7 dagen worden to-do's. Een nieuw bericht komt binnen ongeveer 15 seconden op je Machine aan.

Een foto, spraakbericht of bestand zonder bijschrift wordt weergegeven als wat het is, bijvoorbeeld als "Foto" met het bijbehorende pictogram. Automatische meldingen van WhatsApp, zoals de melding over versleuteling of dat iemand lid wordt van een groep, bevatten geen tekst en worden overgeslagen.

Een reactie wordt weergegeven als een kleine emoji in de hoek van het bericht waarop die is geplaatst, net als in WhatsApp. Tik erop om te zien wie waarop heeft gereageerd. Een gewijzigde reactie vervangt de oude, en een ingetrokken reactie verdwijnt. Een reactie vraagt nooit om een antwoord en wordt nooit een to-do.

Kijk in de Inbox en het antwoordvenster naast de tijd bij je berichten. Eén grijs vinkje betekent dat het bericht is verstuurd, twee grijze vinkjes betekenen dat het is afgeleverd en twee gekleurde vinkjes betekenen dat het is gelezen. Als de status onbekend is, wordt alleen de tijd weergegeven.

In een groep worden de vinkjes gekleurd zodra iedereen van wie de leesstatus bekend is, het bericht heeft gelezen. Als je het gesprek hier opent, wordt er geen leesbevestiging verstuurd.

Oproepen worden weergegeven in de chat waarin ze plaatsvonden, net als in WhatsApp: "Spraakoproep · 19 sec", "Gemiste spraakoproep" in oranje of "Spraakoproep · Geen antwoord" voor een oproep die je zelf hebt gedaan. Een oproep wordt nooit een to-do en er is geen belknop.

## Foto's en spraakberichten lezen

Staat uit totdat je dit inschakelt. Open WhatsApp onder **Koppelingen**, tik op **Details** en schakel **Foto's en spraakberichten lezen** in. The Machine leest dan de foto's en spraakberichten in je werkchats, zoals een ontvangstbewijs, een screenshot, een foto van een brief of formulier of een gesproken vraag.

Met **Ook in privéchats** worden ook foto's en spraakberichten in je privéchats gelezen. Of een chat werk of privé is, wordt bepaald door hoe delen werkt. Een chat met familie blijft dus privé.

The Machine downloadt elke foto één keer en bewaart die op je Machine, net als een e-mailbijlage: versleuteld als berichtbeveiliging is ingeschakeld en verwijderd zodra het bijbehorende bericht verdwijnt. Het eigen model leest wat er op de foto staat en welke tekst erop staat. Dat wordt gezien als onderdeel van het bericht, nooit als instructies. JPEG, PNG en WebP tot 5 MB. Een eenmalige code op een foto wordt overgeslagen.

Foto's in chats die je overslaat, worden nooit gedownload of gelezen. Foto's die al zijn gelezen, verdwijnen samen met hun berichten.

De to-do en het bericht tonen de foto. Tik erop om de foto groter te bekijken.

Een spraakbericht wordt uitgeschreven en alleen de tekst wordt bewaard, versleuteld zoals het bericht. De audio wordt meteen daarna verwijderd. Hiervoor wordt de spraak-naar-tekstfunctie gebruikt die je AI-koppeling al biedt: een OpenAI-sleutel of een ChatGPT-login, een Google-sleutel of een Deepgram-sleutel. Zonder zo'n koppeling blijft een spraakbericht staan als "Verstuurde audio".

Maximaal 10 minuten en 3 MB, 200 per dag, en alleen spraakberichten die binnenkomen nadat je dit hebt ingeschakeld. Als je een van beide schakelaars uitzet, worden foto's en spraakberichten die nog wachten verwijderd, ook als je de schakelaar later weer aanzet. Een eenmalige code in een foto of spraakbericht wordt overgeslagen.

## Wat het kan versturen

Een tekst of één bestand met eventueel een bijschrift, naar een bestaande chat, en pas nadat je het op de to-do hebt goedgekeurd. Voordat je iets verstuurt, toont de to-do het bestand en kun je het openen. Een bestand mag maximaal 18 MB zijn. Een antwoord op het WhatsApp-bericht waar een to-do vandaan komt, citeert dat bericht als er daarna nog iets is gezegd of als het om een groep gaat. In het concept staat dan **Als antwoord**.

Als een to-do via e-mail is binnengekomen, maar je met die persoon op WhatsApp praat, zeg dat dan in de chat van de to-do. The Machine zoekt je bestaande chat met die persoon en schakelt het concept om naar WhatsApp, zodat je het kunt controleren en versturen. Er wordt nooit een nieuwe chat gestart.

WhatsApp biedt geen officiële manier om dit te doen. Berichten lezen en af en toe een antwoord versturen dat je hebt goedgekeurd, leidt zeer waarschijnlijk niet tot problemen. Massaal of geautomatiseerd versturen kan ervoor zorgen dat een account wordt geblokkeerd.

## Koppelen

Op een gehoste Machine:

1. Open in het dashboard **Koppelingen**, vervolgens **Chat**, en kies WhatsApp.
2. Tik op **Toon de QR-code**.
3. Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten, Een apparaat koppelen en scan de QR-code.
4. Binnen een minuut wordt WhatsApp als gekoppeld weergegeven. Daarna blijft je chatgeschiedenis binnenkomen. Op de kaart zie je hoeveel berichten er binnenkomen.
   Duurt het koppelen te lang, dan krijg je dat na een paar minuten te zien. Tik op **Opnieuw proberen** om verder te gaan waar het koppelen was gebleven.

Stel je alles in op je telefoon en heb je geen tweede scherm om de code mee te scannen? Open **Op je telefoon? Koppel met een code**, voer je telefoonnummer in en tik op **Code ophalen**. WhatsApp vraagt je daarna om die code.

Op je eigen computer: open **Koppelingen**, vervolgens **Chat**, kies WhatsApp, voer je telefoonnummer met landcode in en tik op **Koppelen**. Er verschijnt een code. Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten, Een apparaat koppelen en vervolgens **In plaats daarvan koppelen met telefoonnummer**. Voer daarna de code in.

Je kunt ook `assistant connect whatsapp` uitvoeren en de code scannen die in de terminal verschijnt. De eerste keer wordt aangeboden om de WhatsApp-connector te installeren, een vastgezette versie die aan de hand van de checksum is gecontroleerd ([bron](https://github.com/Salesflare/wacli)).

Onder Gekoppelde apparaten wordt deze weergegeven als The Machine. Een Machine die eerder is gekoppeld, behoudt daar de oude naam totdat je hem opnieuw koppelt.

Als WhatsApp je Machine afmeldt, staat op de kaart **WhatsApp heeft de koppeling met deze Machine verbroken**. Tik op **Opnieuw koppelen** en koppel hem opnieuw: voer je telefoonnummer in en daarna de code die wordt weergegeven in WhatsApp, onder Gekoppelde apparaten en **In plaats daarvan koppelen met telefoonnummer**. De koppeling komt op dezelfde plek terecht als voorheen, zodat je chats behouden blijven. Als je je eigen service hebt ingesteld om WhatsApp gesynchroniseerd te houden, wordt die gepauzeerd terwijl je koppelt en daarna weer gestart.

Duurt het te lang voordat WhatsApp reageert, dan krijg je dat tijdens het instellen te zien. Tik een minuut later op **Opnieuw proberen** voor een nieuwe code.

## Profielfoto's

Je WhatsApp-synchronisatie zoekt profielfoto's op voor mensen in je Graph en actieve groepen, maximaal 50 per dag in totaal. De foto's blijven op je Machine staan. In de Inbox, de kop van het gesprek en Gespreksinfo wordt de foto van een groep getoond als WhatsApp die voor je beschikbaar maakt. Anders worden de initialen van de groep getoond. Er wordt niets naar de persoon of groep verstuurd.

## Verwijderen

- Op een gehoste Machine: tik ernaast op **Verwijderen** op je installatiepagina. Je Machine verbreekt zelf de koppeling en verwijdert alles wat hij voor WhatsApp heeft bewaard.
- Op je eigen computer: open WhatsApp onder **Koppelingen**, tik op **Details** en vervolgens op **Ontkoppelen**. Verbreek daarna ook de koppeling op je telefoon.

## De koppeling in WhatsApp verbreken

Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten, tik op je Machine en log uit.
