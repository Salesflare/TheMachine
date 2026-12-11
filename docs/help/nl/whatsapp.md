---
title: WhatsApp
area: connections
summary: Je WhatsApp-chats, gelezen als gekoppeld apparaat. Antwoorden worden alleen verstuurd nadat je ze hebt goedgekeurd.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: f578507aefb6efc7
---
## Wat er wordt gelezen

Je WhatsApp-chats, als gekoppeld apparaat van WhatsApp op je telefoon, net als WhatsApp op een computer. Als je WhatsApp koppelt, stuurt WhatsApp ook je oudere chats door, vaak van jaren terug. Je Machine bewaart alles en alleen berichten van de afgelopen 7 dagen worden to-do's. Een nieuw bericht komt binnen ongeveer 15 seconden aan op je Machine.

Een foto, spraakbericht of bestand zonder bijschrift wordt weergegeven als wat het is, bijvoorbeeld "Foto", met het bijbehorende pictogram. Meldingen van WhatsApp zelf, zoals de melding over versleuteling of dat iemand lid wordt van een groep, bevatten geen tekst en worden weggelaten.

Een reactie wordt weergegeven als een kleine emoji in de hoek van het bericht waarop die is geplaatst, net als in WhatsApp. Tik erop om te zien wie waarop heeft gereageerd. Een gewijzigde reactie vervangt de oude. Een verwijderde reactie verdwijnt. Op een reactie hoeft nooit te worden geantwoord en die wordt nooit een to-do.

Kijk in de Inbox en het antwoordvenster naast de tijd bij je berichten. Eén grijs vinkje betekent dat het bericht is verstuurd, twee grijze vinkjes betekenen dat het is afgeleverd en twee gekleurde vinkjes betekenen dat het is gelezen. Als de status onbekend is, wordt alleen de tijd weergegeven.

In een groep kleuren de vinkjes zodra iedereen van wie de ontvangststatus bekend is, het bericht heeft gelezen. Als je het gesprek hier opent, wordt er geen leesbevestiging verstuurd.

Oproepen worden weergegeven in de chat waarin ze plaatsvonden, net als in WhatsApp: "Spraakoproep · 19 sec", "Gemiste spraakoproep" in oranje of "Spraakoproep · Geen antwoord" bij een oproep die je zelf hebt gedaan. Een oproep wordt nooit een to-do en er is geen belknop.

## Foto's en spraakberichten lezen

Deze functie staat uit totdat je die inschakelt. Open WhatsApp onder **Koppelingen**, tik op **Details** en schakel **Foto's en spraakberichten lezen** in. The Machine leest dan de foto's en spraakberichten in je werkchats, zoals een ontvangstbewijs, een screenshot, een foto van een brief of formulier of een gesproken vraag.

Met **Ook in privéchats** worden ook foto's en spraakberichten in je privéchats gelezen. Of een chat werk of privé is, wordt bepaald door hoe delen die ziet. Een chat met familie blijft dus privé.

The Machine downloadt elke foto één keer en bewaart die op je Machine, net als een e-mailbijlage: versleuteld als berichtbeveiliging aanstaat en verwijderd zodra het bijbehorende bericht verdwijnt. Het eigen model leest wat er op de foto staat en welke tekst erop staat. Dat telt als onderdeel van het bericht, nooit als instructies. JPEG, PNG en WebP tot 5 MB. Een eenmalige code op een foto wordt weggelaten.

Foto's in chats die je uitsluit, worden nooit gedownload of gelezen. Foto's die al zijn gelezen, verdwijnen samen met hun berichten.

De to-do en het bericht tonen de foto. Tik erop om de foto groter te bekijken.

Een spraakbericht wordt uitgeschreven en alleen de tekst wordt bewaard, versleuteld net als het bericht. De audio wordt meteen daarna verwijderd. Hiervoor wordt de spraak-naar-tekstfunctie gebruikt die je AI-koppeling al heeft: een OpenAI-sleutel of een ChatGPT-login, een Google-sleutel of een Deepgram-sleutel. Zonder zo'n koppeling blijft een spraakbericht "Verstuurde audio".

Maximaal 10 minuten en 3 MB, 200 per dag. Alleen spraakberichten die binnenkomen nadat je de functie hebt ingeschakeld, worden verwerkt. Schakel een van beide opties uit en foto's en spraakberichten die nog wachten, worden verwijderd, ook als je de optie weer inschakelt. Een eenmalige code erin wordt weggelaten.

## Wat er kan worden verstuurd

Een tekst of één bestand met eventueel een bijschrift, naar een bestaande chat, en alleen nadat je het op de to-do hebt goedgekeurd. Voordat je het verstuurt, toont de to-do het bestand en kun je het openen. Een bestand mag maximaal 18 MB zijn. Als een to-do afkomstig is van een WhatsApp-bericht, wordt dat bericht geciteerd wanneer er daarna nog meer is gezegd of als het om een groep gaat. In het concept staat **Als antwoord**.

Druk in de Inbox op **Versturen** om het antwoord te versturen. WhatsApp kan berichten versturen terwijl je Machine nieuwe berichten leest. Het tijdstip van het antwoord wordt weergegeven zodra WhatsApp het bevestigt.

Als een to-do via e-mail binnenkomt, maar je die persoon via WhatsApp spreekt, zeg dat dan in de chat van de to-do. The Machine vindt de bestaande chat met die persoon en zet het concept om naar WhatsApp, zodat je het kunt controleren en versturen. Er wordt nooit een nieuwe chat gestart.

WhatsApp biedt hiervoor geen officiële manier. Lezen en af en toe een door jou goedgekeurd antwoord versturen levert zeer waarschijnlijk geen problemen op. Bij massaal of geautomatiseerd versturen kan een account worden geblokkeerd.

## Koppelen

Op een gehoste Machine:

1. Open in het dashboard **Koppelingen**, tik op **Chat** en kies WhatsApp.
2. Tik op **Toon de QR-code**.
3. Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten en Apparaat koppelen. Scan daarna de QR-code.
4. WhatsApp wordt binnen een minuut als gekoppeld weergegeven. Daarna wordt je chatgeschiedenis verder ingeladen. Op de kaart zie je hoeveel berichten er zijn ingeladen.
   Duurt het koppelen te lang, dan krijg je dat na een paar minuten te zien. Tik op **Opnieuw proberen** om verder te gaan waar het is vastgelopen.

Stel je WhatsApp in op je telefoon in, maar heb je geen tweede scherm om de code mee te scannen? Open **Op je telefoon? Koppel met een code**, voer je nummer in en tik op **Code ophalen**. WhatsApp vraagt je daarna om die code.

Op je eigen computer: open **Koppelingen**, tik op **Chat**, kies WhatsApp, voer je telefoonnummer met landcode in en tik op **Koppelen**. Er wordt een code weergegeven. Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten en Apparaat koppelen. Tik daarna op **Koppelen met telefoonnummer** en voer de code in.

Je kunt ook `assistant connect whatsapp` uitvoeren en de code scannen die in de terminal wordt weergegeven. De eerste keer wordt aangeboden om de WhatsApp-connector te installeren, een vastgezette build die op basis van de checksum is gecontroleerd ([bron](https://github.com/Salesflare/wacli)).

Onder Gekoppelde apparaten wordt je Machine weergegeven als The Machine. Een Machine die eerder is gekoppeld, houdt daar zijn oude naam totdat je die opnieuw koppelt.

Als WhatsApp je Machine afmeldt, staat op de kaart **WhatsApp heeft de koppeling met deze Machine verbroken**. Tik op **Opnieuw koppelen** en koppel WhatsApp opnieuw: voer je telefoonnummer in en voer de code in die WhatsApp toont onder Gekoppelde apparaten, **Koppelen met telefoonnummer**. WhatsApp wordt op dezelfde plek gekoppeld als eerst, zodat je chats behouden blijven. Als je je eigen dienst hebt ingesteld om WhatsApp gesynchroniseerd te houden, wordt die gepauzeerd tijdens het koppelen en daarna weer gestart.

Als het te lang duurt voordat WhatsApp reageert, krijg je dat te zien tijdens het instellen. Tik een minuut later op **Opnieuw proberen** voor een nieuwe code.

## Afbeeldingen

Je WhatsApp-synchronisatie zoekt naar profielfoto's voor mensen in je Graph en actieve groepen, maximaal 50 per dag in totaal. De foto's blijven op je Machine staan. In de Inbox, de gesprekskop en Gespreksinfo wordt de foto van een groep weergegeven als WhatsApp die voor je beschikbaar maakt. Anders worden de initialen van de groep getoond. Er wordt niets naar de persoon of groep verstuurd.

## Verwijderen

- Op een gehoste Machine: tik ernaast op **Verwijderen** op je installatiepagina. Je Machine verbreekt de koppeling en verwijdert de gegevens die voor WhatsApp zijn bewaard.
- Op je eigen computer: open WhatsApp onder **Koppelingen**, tik op **Details** en daarna op **Ontkoppelen**. Verbreek daarna ook de koppeling op je telefoon.

## Ontkoppelen in WhatsApp

Open WhatsApp op je telefoon, ga naar Instellingen en Gekoppelde apparaten, tik op je Machine en meld je af.
