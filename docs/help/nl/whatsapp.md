---
title: WhatsApp
area: connections
summary: Je WhatsApp-chats, gelezen als gekoppeld apparaat. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 0bc7c678d1cfc802
---
## Wat het leest

Je WhatsApp-chats, als gekoppeld apparaat van WhatsApp op je telefoon, net als WhatsApp op een computer. Zodra je de koppeling maakt, stuurt WhatsApp ook je oudere chats door, vaak van jaren geleden. Je Machine bewaart alles, maar alleen berichten van de afgelopen 7 dagen worden to-do's. Een nieuw bericht komt binnen ongeveer 15 seconden aan bij je Machine.

Een foto, spraakbericht of bestand zonder bijschrift wordt weergegeven als wat het is, bijvoorbeeld "Foto", met het bijbehorende pictogram. WhatsApp-meldingen zelf, zoals de melding over versleuteling of dat iemand lid wordt van een groep, bevatten geen tekst en worden overgeslagen.

Een reactie wordt weergegeven als een kleine emoji in de hoek van het bericht waarop is gereageerd, net als in WhatsApp. Tik erop om te zien wie waarop heeft gereageerd. Een gewijzigde reactie vervangt de oude, en een ingetrokken reactie verdwijnt. Een reactie hoeft nooit beantwoord te worden en wordt nooit een to-do.

Kijk in de inbox en het antwoordvenster naast de tijd bij je berichten. Eén grijs vinkje betekent dat het bericht is verstuurd, twee grijze vinkjes dat het is afgeleverd en twee gekleurde vinkjes dat het is gelezen. Als de status onbekend is, zie je alleen de tijd.

Als iemand in een groep wordt vermeld, toont het bericht "@" en diens naam, net als in WhatsApp. Als The Machine die persoon kent, linkt de naam naar diens pagina. Als er geen naam is opgeslagen, wordt het nummer getoond.

In een groep worden de vinkjes gekleurd zodra iedereen van wie de leesbevestiging bekend is het bericht heeft gelezen. Als je het gesprek hier opent, wordt er geen leesbevestiging verstuurd.

Oproepen worden weergegeven in de chat waarin ze plaatsvonden, net als in WhatsApp: "Spraakoproep · 19 sec", "Gemiste spraakoproep" in oranje of "Spraakoproep · Geen antwoord" als je zelf hebt gebeld. Een oproep wordt nooit een to-do en er is geen belknop.

## Foto's en spraakberichten lezen

Deze functie staat uit totdat je haar inschakelt. Open WhatsApp onder **Koppelingen** en vervolgens **Details**. Schakel **Foto's en spraakberichten lezen** in. The Machine leest dan de foto's en spraakberichten in je werkchats, zoals een ontvangstbewijs, screenshot, foto van een brief of formulier, of een gesproken vraag.

Met **Ook in privéchats** worden ook de foto's en spraakberichten in je privéchats gelezen. Of een chat privé of zakelijk is, wordt bepaald door hoe delen de chat ziet. Een chat met familie blijft dus privé.

The Machine downloadt elke foto één keer en bewaart die op je Machine, net als een e-mailbijlage: versleuteld als berichtbeveiliging is ingeschakeld en verwijderd zodra het bijbehorende bericht verdwijnt. Het eigen model leest wat er op de foto staat en welke tekst erop staat. Dat geldt als onderdeel van het bericht, nooit als instructie. JPEG, PNG en WebP tot 5 MB. Een eenmalige code op een foto wordt overgeslagen.

Foto's in chats die je uitsluit, worden nooit gedownload of gelezen. Foto's die al zijn gelezen, verdwijnen samen met de bijbehorende berichten.

De to-do en het bericht tonen de foto. Tik erop om de foto op volledig formaat te bekijken.

Een spraakbericht wordt uitgeschreven. Alleen de tekst wordt bewaard, versleuteld zoals het bericht. De audio wordt meteen daarna verwijderd. Hiervoor wordt de spraak-naar-tekstfunctie gebruikt die je AI-koppeling al heeft: een OpenAI-sleutel, een ChatGPT-login, een Google-sleutel of een Deepgram-sleutel. Zonder zo'n koppeling blijft een spraakbericht "Verstuurde audio".

Maximaal 10 minuten en 3 MB, 200 per dag. Alleen spraakberichten die binnenkomen nadat je de functie hebt ingeschakeld, worden verwerkt. Als je een van beide schakelaars uitzet, worden foto's en spraakberichten die nog wachten verwijderd, ook als je de functie weer inschakelt. Een eenmalige code erin wordt overgeslagen.

## Wat het kan versturen

Verstuur een tekst of één bestand van maximaal 18 MB, met eventueel een bijschrift, in een bestaande chat. Voordat je iets vanuit een to-do verstuurt, kun je het bestand vanuit het concept openen.

Als je in het gesprek typt, wordt je bericht zonder citaat verstuurd. Een to-do-concept citeert het oorspronkelijke bericht alleen als iemand anders sindsdien iets in dezelfde chat heeft geschreven. Het concept krijgt dan het label **Als antwoord**.

Druk in de inbox op **Versturen** om je antwoord te beginnen. WhatsApp kan berichten versturen terwijl je Machine nieuwe berichten leest. Het antwoord toont de tijd zodra WhatsApp de verzending bevestigt.

Typ **@** en kies iemand uit de lijst met groepsleden om die persoon in een groep te taggen, of typ verder om de lijst te verfijnen. Gebruik de pijltjestoetsen en Enter of Tab, of tik op een naam. De naam wordt gemarkeerd in je bericht. Met Backspace verwijder je de hele naam. Als je het bericht verstuurt, krijgt die persoon een echte tag, net als bij een bericht vanaf je telefoon. Als The Machine een concept schrijft, tagt hij groepsleden op dezelfde manier.

De lijst toont de groepsleden die WhatsApp op je Machine weergeeft. Als twee leden dezelfde naam hebben, wordt geen van beiden getoond. Een tag in het bijschrift van een bestand wordt als gewone tekst verstuurd.

Als een to-do via e-mail is binnengekomen, maar je contact hebt met die persoon via WhatsApp, zeg dat dan in de chat van de to-do. The Machine vindt je bestaande chat met die persoon en schakelt het concept over naar WhatsApp, zodat je het kunt controleren en versturen. Hij begint nooit een nieuwe chat.

WhatsApp biedt hier geen officiële manier voor. Berichten lezen en af en toe een antwoord versturen dat je hebt goedgekeurd, leidt zeer waarschijnlijk niet tot problemen. Door massaal of automatisch berichten te versturen, kan een account worden geblokkeerd.

Beweeg de muis over een bericht of houd het ingedrukt om met je gekoppelde WhatsApp te reageren. Kies dezelfde emoji opnieuw om de reactie te verwijderen, of kies een andere emoji om die te vervangen.

## Koppelen

Op een gehoste Machine:

1. Open **Koppelingen** in het dashboard, kies **Chat** en selecteer WhatsApp.
2. Druk op **Toon de QR-code**.
3. Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten en Een apparaat koppelen, en scan de QR-code.
4. Binnen een minuut wordt WhatsApp als gekoppeld weergegeven. Daarna blijft je chatgeschiedenis binnenkomen. Op de kaart zie je hoeveel berichten er binnenkomen.
   Als het koppelen te lang duurt, krijg je na een paar minuten een melding. Druk op **Opnieuw proberen** om verder te gaan waar het is vastgelopen.

Stel je alles in op je telefoon en heb je geen tweede scherm om de code mee te scannen? Open **Op je telefoon? Koppel met een code**, voer je nummer in en druk op **Code ophalen**. WhatsApp vraagt je vervolgens om die code.

Op je eigen computer: open **Koppelingen**, kies **Chat** en selecteer WhatsApp. Voer je telefoonnummer met landcode in en druk op **Koppelen**. Er wordt een code getoond. Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten, Een apparaat koppelen en vervolgens **Koppelen met telefoonnummer**. Voer de code in.

Je kunt ook `assistant connect whatsapp` uitvoeren en de code scannen die in de terminal verschijnt. De eerste keer wordt aangeboden om de WhatsApp-connector te installeren, een vastgezette build die aan de hand van de checksum is gecontroleerd ([bron](https://github.com/Salesflare/wacli)).

Onder Gekoppelde apparaten wordt hij weergegeven als The Machine. Een Machine die eerder is gekoppeld, behoudt daar de oude naam totdat je hem opnieuw koppelt.

Als WhatsApp je Machine afmeldt, staat op de kaart **WhatsApp heeft de koppeling met deze Machine verbroken**. Druk op **Opnieuw koppelen** en koppel hem opnieuw: voer je telefoonnummer in en daarna de code die in WhatsApp wordt getoond onder Gekoppelde apparaten en **Koppelen met telefoonnummer**. De koppeling wordt op dezelfde plek gemaakt als eerst, zodat je chats behouden blijven. Als je zelf een dienst hebt ingesteld om WhatsApp gesynchroniseerd te houden, wordt die gepauzeerd zolang je opnieuw koppelt en daarna weer gestart.

Als WhatsApp te lang doet over reageren, krijg je daar tijdens het instellen een melding van. Druk een minuut later op **Opnieuw proberen** voor een nieuwe code.

## Profielfoto's

Je WhatsApp-synchronisatie zoekt profielfoto's op voor mensen in je Graph en actieve groepen, tot maximaal 50 per dag in totaal. De foto's blijven op je Machine staan. In de inbox, de kop van het gesprek en Gespreksinfo wordt de groepsfoto getoond als WhatsApp die voor je beschikbaar maakt. Anders worden de initialen van de groep getoond. Er wordt niets naar de persoon of groep verstuurd.

Als iemand diens profielfoto verbergt voor mensen die niet in de contacten staan, worden de initialen getoond totdat die persoon je nummer opslaat. Zolang je blijft chatten, wordt de profielfoto om de paar dagen opnieuw opgehaald.

## Verwijderen

- Op een gehoste Machine: druk op **Verwijderen** ernaast op je installatiepagina. Je Machine verbreekt zelf de koppeling en verwijdert wat hij voor WhatsApp heeft bewaard.
- Op je eigen computer: open WhatsApp onder **Koppelingen**, kies **Details** en daarna **Ontkoppelen**. Verbreek vervolgens ook op je telefoon de koppeling.

## De koppeling in WhatsApp verbreken

Open WhatsApp op je telefoon, ga naar Instellingen en Gekoppelde apparaten, tik op je Machine en log uit.
