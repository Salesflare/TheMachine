---
title: WhatsApp
area: connections
summary: Je WhatsApp-chats worden gelezen via een gekoppeld apparaat. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 91091da39132d38c
---
## Wat wordt gelezen

Je WhatsApp-chats, via een gekoppeld apparaat van WhatsApp op je telefoon, net als WhatsApp op een computer. Als je WhatsApp koppelt, stuurt WhatsApp ook je oudere chats door, vaak van jaren geleden. Je Machine bewaart alles, maar alleen berichten van de afgelopen 7 dagen worden to-do's. Een nieuw bericht komt binnen ongeveer 15 seconden aan op je Machine.

Een foto, spraakbericht of bestand zonder bijschrift wordt weergegeven als wat het is, zoals "Foto", met het bijbehorende pictogram. WhatsApp-meldingen, zoals de melding over versleuteling of dat iemand lid wordt van een groep, bevatten geen tekst en worden weggelaten.

Een reactie wordt weergegeven als een kleine emoji in de hoek van het bericht waarop is gereageerd, net als in WhatsApp. Tik erop om te zien wie waarop heeft gereageerd. Een gewijzigde reactie vervangt de vorige en een ingetrokken reactie verdwijnt. Een reactie hoeft nooit beantwoord te worden en wordt nooit een to-do.

Kijk in de Inbox en het antwoordvenster naast de tijd bij je berichten. Eén grijs vinkje betekent dat het bericht is verstuurd, twee grijze vinkjes betekenen dat het is afgeleverd en twee gekleurde vinkjes betekenen dat het is gelezen.

In een groep worden de vinkjes gekleurd zodra iedereen van wie een leesbevestiging bekend is het bericht heeft gelezen. Zonder leesbevestiging blijven de vinkjes grijs. Als je het gesprek hier opent, wordt er geen leesbevestiging verstuurd.

Oproepen worden weergegeven in de chat waarin ze plaatsvonden, net als in WhatsApp: "Spraakoproep · 19 sec", "Gemiste spraakoproep" in oranje of "Spraakoproep · Geen antwoord" voor een oproep die je zelf hebt gedaan. Een oproep wordt nooit een to-do en er is geen belknop.

## Foto's en spraakberichten lezen

Deze optie staat uit totdat je die inschakelt. Open WhatsApp onder **Koppelingen**, tik op **Details** en schakel **Foto's en spraakberichten lezen** in. The Machine leest dan de foto's en spraakberichten in je werkchats, zoals een ontvangstbewijs, screenshot, foto van een brief of formulier, of een ingesproken vraag.

Met **Ook in privéchats** worden foto's en spraakberichten in je privéchats ook gelezen. Of een chat werk of privé is, wordt bepaald door hoe delen die chat ziet. Een chat met familie blijft dus privé.

The Machine downloadt elke foto één keer en bewaart die op je Machine, net als een e-mailbijlage. De foto wordt versleuteld zolang berichtbeveiliging aanstaat en verwijderd zodra het bijbehorende bericht wordt verwijderd. Het eigen model leest wat er op de foto staat en de tekst erin. Dat telt als onderdeel van het bericht, nooit als instructie. JPEG, PNG en WebP tot 5 MB worden ondersteund. Een eenmalige code op een foto wordt weggelaten.

Foto's in chats die je uitsluit, worden nooit gedownload of gelezen. Foto's die al gelezen zijn, worden samen met hun berichten verwijderd.

De to-do en het bericht tonen de foto. Tik erop om de foto groter te bekijken.

Een spraakbericht wordt uitgeschreven en alleen de tekst wordt bewaard, versleuteld zoals het bericht. De audio wordt meteen daarna verwijderd. Hiervoor wordt de spraak-naar-tekstfunctie gebruikt die je AI-verbinding al heeft: een OpenAI-sleutel of ChatGPT-login, een Google-sleutel of een Deepgram-sleutel. Zonder zo'n verbinding blijft een spraakbericht staan als "Verzonden audio".

Maximaal 10 minuten en 3 MB, 200 per dag, en alleen spraakberichten die binnenkomen nadat je deze optie hebt ingeschakeld. Als je een van de schakelaars uitzet, worden de foto's en spraakberichten die nog klaarstaan verwijderd, ook als je de optie daarna weer inschakelt. Een eenmalige code in een foto of spraakbericht wordt weggelaten.

## Wat kan worden verstuurd

Een tekst of één bestand met eventueel een bijschrift, naar een bestaande chat, en alleen nadat je het bericht op de to-do hebt goedgekeurd. Voor je het verstuurt, toont de to-do het bestand en kun je het openen. Een bestand mag maximaal 18 MB zijn. Als je antwoordt op het WhatsApp-bericht waar een to-do vandaan komt, wordt dat bericht geciteerd als er daarna meer is gezegd of als het in een groep was. In het concept staat dan **Als antwoord**.

Krijg je een to-do via e-mail, maar chat je met die persoon via WhatsApp? Geef dat dan aan in de chat van de to-do. The Machine zoekt je bestaande chat met die persoon en schakelt het concept over naar WhatsApp, zodat je het kunt controleren en versturen. Er wordt nooit een nieuwe chat gestart.

WhatsApp biedt hiervoor geen officiële mogelijkheid. Lezen en af en toe een antwoord versturen dat je hebt goedgekeurd, leidt zeer waarschijnlijk niet tot problemen. Massaal of automatisch berichten versturen kan ervoor zorgen dat een account wordt geblokkeerd.

## Koppelen

Op een gehoste Machine:

1. Open in het dashboard **Koppelingen**, daarna **Chat**, en kies WhatsApp.
2. Tik op **Toon de QR-code**.
3. Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten en Apparaat koppelen, en scan de QR-code.
4. WhatsApp wordt binnen een minuut als gekoppeld weergegeven. Daarna blijft je chatgeschiedenis binnenkomen. Op de kaart zie je hoeveel berichten er binnenkomen.
   Duurt het koppelen te lang, dan krijg je daar na een paar minuten een melding van. Tik op **Opnieuw proberen** om verder te gaan waar je was gebleven.

Stel je WhatsApp in op je telefoon en heb je geen tweede scherm om de code mee te scannen? Open **Op je telefoon? Koppel met een code**, voer je telefoonnummer in en tik op **Code ophalen**. WhatsApp vraagt je vervolgens om die code.

Op je eigen computer: open **Koppelingen**, daarna **Chat**, kies WhatsApp, voer je telefoonnummer met landcode in en tik op **Koppelen**. Er verschijnt een code. Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten, Apparaat koppelen en daarna **Koppelen met telefoonnummer**. Voer vervolgens de code in.

Je kunt ook `assistant connect whatsapp` uitvoeren en de code scannen die in de terminal verschijnt. De eerste keer wordt aangeboden om de WhatsApp-connector te installeren, een vastgezette versie die aan de hand van de checksum is gecontroleerd ([bron](https://github.com/Salesflare/wacli)).

Onder Gekoppelde apparaten wordt hij weergegeven als The Machine. Een Machine die al eerder was gekoppeld, behoudt daar de oude naam totdat je hem opnieuw koppelt.

Als WhatsApp je Machine afmeldt, staat op de kaart **WhatsApp heeft de koppeling met deze Machine verbroken**. Tik op **Opnieuw koppelen** en koppel WhatsApp opnieuw: voer je telefoonnummer in en daarna de code die je vindt in WhatsApp onder Gekoppelde apparaten, **Koppelen met telefoonnummer**. De koppeling komt op dezelfde plek terecht als voorheen, zodat je chats behouden blijven. Als je zelf een dienst hebt ingesteld om WhatsApp gesynchroniseerd te houden, wordt die gepauzeerd tijdens het koppelen en daarna weer gestart.

Als WhatsApp te lang nodig heeft om te reageren, krijg je daar tijdens het instellen een melding van. Tik een minuut later op **Opnieuw proberen** voor een nieuwe code.

## Profielfoto's

WhatsApp zoekt profielfoto's op voor mensen in je Graph en actieve groepen, maximaal 50 per dag in totaal. De foto's blijven op je Machine. In de Inbox, de gesprekskop en de gespreksinfo wordt de foto van een groep weergegeven als WhatsApp die beschikbaar maakt. Anders worden de initialen van de groep getoond. Er wordt niets naar de persoon of groep verstuurd.

## Verwijderen

- Op een gehoste Machine: tik op **Verwijderen** ernaast op je installatiepagina. Je Machine verbreekt de koppeling en verwijdert de WhatsApp-gegevens die hij heeft bewaard.
- Op je eigen computer: open WhatsApp onder **Koppelingen**, tik op **Details** en daarna op **Ontkoppelen**. Verbreek daarna ook de koppeling op je telefoon.

## Ontkoppelen in WhatsApp

Open WhatsApp op je telefoon, ga naar Instellingen en Gekoppelde apparaten, tik op je Machine en meld je af.
