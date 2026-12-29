---
title: WhatsApp
area: connections
summary: Je WhatsApp-chats worden gelezen via een gekoppeld apparaat. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, machine/sources/whatsapp_images.py, machine/sources/whatsapp_hd.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 31b7e030be9a38ba
---
## Wat er wordt gelezen

Je WhatsApp-chats worden gelezen via een gekoppeld apparaat van WhatsApp op je telefoon, net als WhatsApp op een computer. Zodra je WhatsApp koppelt, stuurt WhatsApp ook je oudere chats door, soms van jaren geleden. Je Machine bewaart alles, maar alleen berichten van de afgelopen 7 dagen worden to-do's. Een nieuw bericht komt binnen ongeveer 15 seconden op je Machine aan.

Standaard staat de instelling op **Privé**. Kies **Werk** en je bedrijf als je de telefoon voor je werk gebruikt. Zie [Werk of privé](connections.md#work-or-personal).

Een foto, spraakbericht of bestand zonder bijschrift wordt weergegeven als wat het is, bijvoorbeeld "Foto", met het bijbehorende pictogram. Meldingen van WhatsApp zelf, zoals de melding over versleuteling of dat iemand lid wordt van een groep, bevatten geen tekst en worden overgeslagen.

Een foto of video die in HD is verstuurd, telt als één bericht, net als in WhatsApp. Een foto wordt in de scherpe versie weergegeven. Een oudere HD-foto kan nog wel twee keer worden weergegeven. Zodra beide versies op het scherm zijn verschenen, worden ze samengevoegd wanneer je de chat de volgende keer opent.

Een chat wordt weergegeven met de naam ervan. Als WhatsApp later de naam van een groep ontdekt, krijgen oudere berichten die naam ook. Een groep zonder naam wordt weergegeven als "WhatsApp-groep", met een paar groepsleden erbij. Iemand die je niet hebt opgeslagen, wordt met het telefoonnummer weergegeven.

Een stem in een poll wordt weergegeven als "Gestemd:" met de keuze en de vraag. Als je Machine de keuze niet kan lezen, wordt de stem niet in je lijsten opgenomen. Een stem vraagt nooit om een antwoord en wordt nooit een to-do.

Een reactie wordt weergegeven als een kleine emoji in de hoek van het bericht waarop is gereageerd, net als in WhatsApp. Tik erop om te zien wie waarop heeft gereageerd. Een gewijzigde reactie vervangt de oude. Een reactie die is ingetrokken, verdwijnt. Een reactie vraagt nooit om een antwoord en wordt nooit een to-do.

Kijk in de Inbox en het antwoordvenster naast de tijd bij je berichten. Eén grijs vinkje betekent dat het bericht is verstuurd, twee grijze vinkjes dat het is afgeleverd en twee gekleurde vinkjes dat het is gelezen. Als de status onbekend is, wordt alleen de tijd weergegeven.

Als iemand in een groep wordt vermeld, toont het bericht "@" en de naam van die persoon, net als in WhatsApp. Als The Machine die persoon kent, linkt de naam naar diens pagina. Als de naam niet is opgeslagen, wordt het telefoonnummer weergegeven.

In een groep worden de vinkjes gekleurd zodra iedereen van wie de leesbevestiging bekend is het bericht heeft gelezen. Als je het gesprek hier opent, wordt er geen leesbevestiging verstuurd.

Oproepen worden weergegeven in de chat waarin ze plaatsvonden, net als in WhatsApp: "Spraakoproep · 19 sec", "Gemiste spraakoproep" in oranje of "Spraakoproep · Geen antwoord" voor een oproep die jij hebt gedaan. Een oproep wordt nooit een to-do en er is geen belknop.

## Foto's en spraakberichten lezen

Deze functie staat uit totdat je die inschakelt. Open WhatsApp bij **Koppelingen**, tik op **Details** en schakel **Foto's en spraakberichten lezen** in. The Machine leest dan de foto's en spraakberichten in je werkchats, zoals een ontvangstbewijs, een screenshot, een foto van een brief of formulier of een gesproken vraag.

Met **Ook in privéchats** worden ook de foto's en spraakberichten in je privéchats gelezen. Of een chat werk of privé is, hangt af van hoe delen die chat ziet. Een chat met familie blijft dus privé.

The Machine downloadt elke foto één keer en bewaart die op je Machine, net als een e-mailbijlage. De foto wordt versleuteld als berichtbeveiliging is ingeschakeld en verwijderd zodra het bericht wordt verwijderd. Het eigen model van The Machine leest wat er op de foto staat en de tekst erin. Dat wordt gezien als onderdeel van het bericht, nooit als instructies. JPEG, PNG en WebP tot 5 MB. Een eenmalige code op een foto wordt overgeslagen.

Foto's in chats die je overslaat, worden nooit gedownload of gelezen. Foto's die al zijn gelezen, worden samen met hun berichten verwijderd.

De to-do en het bericht tonen de foto. Tik erop om de foto groter te bekijken.

Een spraakbericht wordt uitgeschreven. Het bericht toont de duur, **Transcript** en wat er is gezegd. Alleen de tekst wordt bewaard, versleuteld zoals het bericht. De audio wordt meteen daarna verwijderd. Hiervoor wordt de spraak-naar-tekstfunctie gebruikt die al beschikbaar is via je AI-koppeling: een OpenAI-sleutel of ChatGPT-login, een Google-sleutel of een Deepgram-sleutel. Zonder een van deze opties blijft een spraakbericht staan als "Verzonden audio".

Als The Machine OpenClaw niet meer gebruikt, schrijft een spraak-naar-tekstmodel dat je hebt ingesteld het bericht uit. Zonder zo'n model schrijft je Machine het zelf uit en verlaat de opname je Machine niet.

Met Included AI worden je spraakberichten naar Microsoft Azure OpenAI gestuurd om ze uit te schrijven, net als de tekst van je berichten. Ze tellen mee voor je maandelijkse gebruik, tot maximaal een kwart daarvan. Verzoeken kunnen ook buiten de EU worden verwerkt.

Maximaal 10 minuten en 3 MB, 200 per dag. Alleen spraakberichten die binnenkomen nadat je de functie hebt ingeschakeld, worden verwerkt. Als je een van de schakelaars uitzet, worden foto's en spraakberichten die nog wachten verwijderd, ook als je de functie weer inschakelt. Een eenmalige code in een foto of spraakbericht wordt overgeslagen.

## Wat er kan worden verstuurd

Verstuur een tekst of één bestand van maximaal 18 MB, eventueel met een bijschrift, naar een bestaande chat. Voordat je iets vanuit een to-do verstuurt, kun je het bestand vanuit het concept openen.

Als je in het gesprek typt, wordt je bericht zonder citaat verstuurd. Een to-do-concept citeert het oorspronkelijke bericht alleen als iemand anders sindsdien iets in dezelfde chat heeft geschreven. Het concept toont dan **Als antwoord**.

Druk in de Inbox op **Versturen** om het antwoord te beginnen. WhatsApp kan berichten versturen terwijl je Machine nieuwe berichten leest. Zodra WhatsApp de verzending bevestigt, wordt de tijd van het antwoord weergegeven.

Typ **@** om iemand in een groep te vermelden en kies die persoon in de lijst met groepsleden. Je kunt ook verder typen om de lijst te verfijnen. Gebruik de pijltoetsen en Enter of Tab, of tik op een naam. De naam wordt gemarkeerd in je bericht. Met Backspace verwijder je de hele naam. Wanneer je het bericht verstuurt, krijgt die persoon een echte vermelding, net als een vermelding vanaf je telefoon. Als The Machine een concept schrijft, vermeldt hij groepsleden op dezelfde manier.

De lijst toont de groepsleden die WhatsApp op je Machine weergeeft. Als twee leden dezelfde naam hebben, wordt geen van beiden getoond. Een vermelding in het bijschrift van een bestand wordt als gewone tekst verstuurd.

Als een to-do via e-mail is binnengekomen, maar je via WhatsApp met die persoon praat, zeg dat dan in de chat van de to-do. The Machine vindt je bestaande chat met die persoon en stelt WhatsApp in als bestemming voor het concept, zodat je het kunt controleren en versturen. Er wordt nooit een nieuwe chat gestart.

WhatsApp biedt hiervoor geen officiële manier. Berichten lezen en af en toe een antwoord versturen dat je hebt goedgekeurd, leidt zeer waarschijnlijk niet tot problemen. Massaal of automatisch versturen kan ervoor zorgen dat een account wordt geblokkeerd.

Beweeg de aanwijzer over een bericht of houd het ingedrukt om via je gekoppelde WhatsApp te reageren. Kies dezelfde emoji opnieuw om de reactie te verwijderen, of kies een andere emoji om die te vervangen.

## WhatsApp koppelen

Op een gehoste Machine:

1. Open **Koppelingen** in het dashboard, tik op **Chat** en kies WhatsApp.
2. Tik op **Toon de QR-code**.
3. Open WhatsApp op je telefoon, ga naar Instellingen en vervolgens naar Gekoppelde apparaten en Apparaat koppelen. Scan de QR-code.
4. WhatsApp wordt binnen een minuut als gekoppeld weergegeven. Daarna worden je chatgeschiedenis en de berichten op de kaart verder ingeladen.
   Duurt het koppelen te lang, dan krijg je na een paar minuten een melding. Tik op **Opnieuw proberen** om verder te gaan waar het is vastgelopen.

Stel je WhatsApp in op je telefoon in en heb je geen tweede scherm om de QR-code mee te scannen? Open **Op je telefoon? Koppel met een code**, voer je telefoonnummer in en tik op **Code ophalen**. WhatsApp vraagt daarna om die code.

Op je eigen computer: open **Koppelingen**, tik op **Chat**, kies WhatsApp, voer je telefoonnummer met landcode in en tik op **Koppelen**. Er wordt een code getoond. Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten en Apparaat koppelen. Tik daarna op **Koppelen met telefoonnummer** en voer de code in.

Je kunt ook `assistant connect whatsapp` uitvoeren en de code scannen die in de terminal wordt getoond. De eerste keer wordt aangeboden om de WhatsApp-koppeling te installeren. Dit is een vastgezette build waarvan de checksum is gecontroleerd ([bron](https://github.com/Salesflare/wacli)).

Onder Gekoppelde apparaten wordt je Machine weergegeven als The Machine. Een Machine die eerder was gekoppeld, houdt daar zijn oude naam totdat je hem opnieuw koppelt.

Als WhatsApp je Machine afmeldt, toont de kaart **WhatsApp heeft de koppeling met deze Machine verbroken**. Tik op **Opnieuw koppelen** en koppel WhatsApp weer: voer je telefoonnummer in en daarna de code die wordt getoond in WhatsApp onder Gekoppelde apparaten, **Koppelen met telefoonnummer**. WhatsApp wordt weer op dezelfde plek gekoppeld, zodat je chats behouden blijven. Als je zelf een service hebt ingesteld om WhatsApp gesynchroniseerd te houden, wordt die gepauzeerd tijdens het koppelen en daarna weer gestart.

Duurt het te lang voordat WhatsApp reageert, dan wordt dat tijdens het instellen gemeld. Tik een minuut later op **Opnieuw proberen** voor een nieuwe code.

## Profielfoto's

WhatsApp synchroniseert profielfoto's van mensen in je Graph en actieve groepen, tot maximaal 50 per dag in totaal. De foto's blijven op je Machine staan. De Inbox, de kop van het gesprek en Gespreksinfo tonen de foto van een groep als WhatsApp die voor jou beschikbaar maakt. Anders worden de initialen van de groep getoond. Er wordt niets naar de persoon of groep verstuurd.

Als iemand zijn foto verbergt voor mensen die die persoon niet heeft opgeslagen, worden de initialen getoond totdat die persoon je nummer opslaat. Zolang je blijft chatten, wordt de foto om de paar dagen opnieuw opgehaald.

## WhatsApp verwijderen

- Op een gehoste Machine: tik op **Verwijderen** ernaast op je installatiepagina. Je Machine koppelt zichzelf los en verwijdert de gegevens die hij voor WhatsApp heeft bewaard.
- Op je eigen computer: open **Koppelingen**, open WhatsApp en tik op **Details**. Tik daarna op **Ontkoppelen**. De chats die je Machine heeft bewaard, blijven staan totdat je **Ontkoppelen en de gegevens verwijderen** kiest of [Gegevens verwijderen](connections.md#remove-one). Ontkoppel WhatsApp daarna ook op je telefoon.

## WhatsApp ontkoppelen

Open WhatsApp op je telefoon, ga naar Instellingen en vervolgens naar Gekoppelde apparaten. Tik op je Machine en meld je af.
