---
title: WhatsApp
area: connections
summary: Je WhatsApp-chats worden gelezen via een gekoppeld apparaat. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, machine/sources/whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 2f3cdf02f348a5c3
---
## Wat er wordt gelezen

Je WhatsApp-chats worden gelezen via een gekoppeld apparaat van WhatsApp op je telefoon, net als WhatsApp op een computer. Wanneer je WhatsApp koppelt, stuurt WhatsApp ook je oudere chats door, soms die van jaren geleden. Je Machine bewaart alles, maar alleen berichten van de afgelopen 7 dagen worden to-do's. Een nieuw bericht staat binnen ongeveer 15 seconden op je Machine.

Een foto, spraakbericht of bestand zonder bijschrift wordt weergegeven als wat het is, bijvoorbeeld ‘Foto’, met het bijbehorende pictogram. Berichten van WhatsApp zelf, zoals de melding over versleuteling of dat iemand lid wordt van een groep, bevatten geen tekst en worden weggelaten.

Een reactie wordt weergegeven als een kleine emoji in de hoek van het bericht waarop is gereageerd, net als in WhatsApp. Tik erop om te zien wie welke reactie heeft gegeven. Een gewijzigde reactie vervangt de oude, en een ingetrokken reactie verdwijnt. Een reactie hoeft nooit beantwoord te worden en wordt nooit een to-do.

Kijk in de Inbox en het antwoordenvenster naast de tijd bij je berichten. Eén grijs vinkje betekent dat het bericht is verstuurd, twee grijze vinkjes betekenen dat het is afgeleverd en twee blauwe vinkjes betekenen dat het is gelezen. Als de status onbekend is, wordt alleen de tijd weergegeven.

Als iemand in een groep wordt getagd, toont het bericht ‘@’ en de naam van die persoon, net als in WhatsApp. Als The Machine die persoon kent, linkt de naam naar diens pagina. Als er geen naam is opgeslagen, wordt het nummer weergegeven.

In een groep worden de vinkjes blauw zodra iedereen van wie de leesbevestiging bekend is het bericht heeft gelezen. Als je het gesprek hier opent, wordt er geen leesbevestiging verstuurd.

Oproepen worden weergegeven in de chat waarin ze plaatsvonden, net als in WhatsApp: ‘Spraakoproep · 19 sec’, ‘Gemiste spraakoproep’ in oranje of ‘Spraakoproep · Geen antwoord’ als jij hebt gebeld. Een oproep wordt nooit een to-do en er is geen belknop.

## Foto's en spraakberichten lezen

Deze functie staat uit totdat je hem inschakelt. Open WhatsApp bij **Koppelingen**, tik op **Details** en schakel **Foto's en spraakberichten lezen** in. The Machine leest dan foto's en spraakberichten in je werkchats, zoals een ontvangstbewijs, een screenshot, een foto van een brief of formulier en een gesproken vraag.

Met **Ook in privéchats** worden ook foto's en spraakberichten in je privéchats gelezen. Of een chat werk of privé is, wordt bepaald door hoe delen de chat ziet. Een chat met familie blijft dus privé.

The Machine downloadt elke foto één keer en bewaart die op je Machine, net als een e-mailbijlage: versleuteld als berichtbeveiliging is ingeschakeld en verwijderd zodra het bijbehorende bericht verdwijnt. Het eigen model van The Machine leest wat er op de foto staat en welke tekst erop staat. Dat wordt gezien als onderdeel van het bericht, nooit als instructies. JPEG, PNG en WebP tot 5 MB. Een eenmalige code op een foto wordt weggelaten.

Foto's in chats die je uitsluit, worden nooit gedownload of gelezen. Foto's die al zijn gelezen, verdwijnen samen met hun berichten.

De to-do en het bericht tonen de foto. Tik erop om hem groot te bekijken.

Een spraakbericht wordt uitgeschreven: het bericht toont de duur, **Transcript** en wat er is gezegd. Alleen de tekst wordt bewaard, versleuteld zoals het bericht. De audio wordt meteen daarna verwijderd. Hiervoor wordt de spraak-naar-tekstfunctie gebruikt die al beschikbaar is via je AI-koppeling: een OpenAI-sleutel of een ChatGPT-login, een Google-sleutel of een Deepgram-sleutel. Zonder een van deze opties blijft een spraakbericht ‘Verzonden audio’.

Bij Included AI worden je spraakberichten naar Microsoft Azure OpenAI gestuurd om ze uit te schrijven, net als de tekst van je berichten. Ze tellen mee voor je maandelijkse gebruik, tot maximaal een kwart daarvan. Verzoeken kunnen ook buiten de EU worden verwerkt.

Maximaal 10 minuten en 3 MB, 200 per dag, en alleen spraakberichten die binnenkomen nadat je de functie hebt ingeschakeld. Als je een van beide schakelaars uitzet, worden de foto's en spraakberichten die nog op verwerking wachten verwijderd, ook als je de functie weer inschakelt. Een eenmalige code in een foto of spraakbericht wordt weggelaten.

## Wat er kan worden verstuurd

Stuur een tekst of één bestand van maximaal 18 MB, eventueel met een bijschrift, naar een bestaande chat. Voordat je iets vanuit een to-do verstuurt, kun je het bestand vanuit het concept openen.

Als je in het gesprek typt, wordt je bericht zonder citaat verstuurd. Een concept van een to-do citeert het oorspronkelijke bericht alleen als iemand anders sindsdien iets in dezelfde chat heeft geschreven. In dat geval staat er **Als antwoord** in het concept.

Klik in de Inbox op **Versturen** om het antwoord te versturen. WhatsApp kan berichten versturen terwijl je Machine nieuwe berichten leest. Zodra WhatsApp het antwoord bevestigt, wordt de tijd ervan weergegeven.

Typ **@** en kies iemand uit de lijst met groepsleden om die persoon in een groep te taggen, of blijf typen om de lijst te verfijnen. Gebruik de pijltjestoetsen en Enter of Tab, of tik op een naam. De naam wordt gemarkeerd in je bericht. Met Backspace verwijder je de hele naam. Wanneer je het bericht verstuurt, krijgt die persoon een echte tag, net als bij een bericht vanaf je telefoon. Een concept dat The Machine schrijft, tagt groepsleden op dezelfde manier.

De lijst toont de groepsleden die WhatsApp op je Machine weergeeft. Als twee leden dezelfde naam hebben, wordt geen van beiden weergegeven. Een tag in het bijschrift van een bestand wordt als gewone tekst verstuurd.

Als een to-do via e-mail binnenkomt, maar je met die persoon chat via WhatsApp, zeg dat dan in de chat van de to-do. The Machine zoekt je bestaande chat met die persoon en schakelt het concept over naar WhatsApp, zodat jij het kunt controleren en versturen. Er wordt nooit een nieuwe chat gestart.

WhatsApp biedt hiervoor geen officiële manier. Lezen en af en toe een antwoord versturen dat je hebt goedgekeurd, leidt zeer waarschijnlijk niet tot problemen. Massaal of automatisch versturen kan ertoe leiden dat een account wordt geblokkeerd.

Beweeg de muis over een bericht of houd het ingedrukt om vanuit je gekoppelde WhatsApp een reactie te geven. Kies dezelfde emoji opnieuw om de reactie te verwijderen, of kies een andere om hem te vervangen.

## Koppelen

Op een gehoste Machine:

1. Open **Koppelingen** in het dashboard, tik op **Chat** en kies WhatsApp.
2. Tik op **Toon de QR-code**.
3. Open WhatsApp op je telefoon, ga naar Instellingen en vervolgens naar Gekoppelde apparaten en Een apparaat koppelen. Scan de QR-code.
4. Binnen een minuut wordt WhatsApp als gekoppeld weergegeven. Daarna blijft je chatgeschiedenis binnenkomen. Op de kaart wordt weergegeven hoeveel berichten er binnenkomen.
   Als het koppelen te lang duurt, krijg je na een paar minuten een melding. Tik op **Opnieuw proberen** om verder te gaan waar het proces is gestopt.

Stel je WhatsApp in op je telefoon in en heb je geen tweede scherm om de code mee te scannen? Open **Op je telefoon? Koppel met een code**, voer je nummer in en tik op **Code ophalen**. WhatsApp vraagt je daarna om die code.

Op je eigen computer: open **Koppelingen**, tik op **Chat**, kies WhatsApp, voer je telefoonnummer met landcode in en tik op **Koppelen**. Er wordt een code weergegeven. Open WhatsApp op je telefoon, ga naar Instellingen en vervolgens naar Gekoppelde apparaten en Een apparaat koppelen. Tik daarna op **In plaats daarvan koppelen met telefoonnummer** en voer de code in.

Je kunt ook `assistant connect whatsapp` uitvoeren en de code scannen die in de terminal wordt weergegeven. De eerste keer wordt aangeboden om de WhatsApp-connector te installeren, een vastgezette build die aan de hand van de checksum is gecontroleerd ([bron](https://github.com/Salesflare/wacli)).

Bij Gekoppelde apparaten wordt The Machine weergegeven. Een Machine die eerder is gekoppeld, behoudt daar de oude naam totdat je hem opnieuw koppelt.

Als WhatsApp je Machine afmeldt, staat er **WhatsApp heeft de koppeling met deze Machine verbroken** op de kaart. Tik op **Opnieuw koppelen** en koppel hem opnieuw: voer je telefoonnummer in en voer de code in die WhatsApp toont bij Gekoppelde apparaten, **In plaats daarvan koppelen met telefoonnummer**. De koppeling wordt op dezelfde plek hersteld, zodat je chats behouden blijven. Als je je eigen dienst hebt ingesteld om WhatsApp gesynchroniseerd te houden, wordt die gepauzeerd terwijl je opnieuw koppelt en daarna weer gestart.

Als WhatsApp te lang doet over een reactie, krijg je daar tijdens het instellen een melding van. Tik een minuut later op **Opnieuw proberen** voor een nieuwe code.

## Foto's

Je WhatsApp-synchronisatie zoekt foto's op van mensen in je Graph en actieve groepen, tot maximaal 50 per dag in totaal. De foto's blijven op je Machine staan. In de Inbox, de kop van het gesprek en Gespreksinformatie wordt de groepsfoto weergegeven als WhatsApp die voor je beschikbaar maakt. Anders worden de initialen van de groep getoond. Er wordt niets naar de persoon of groep verstuurd.

Als iemand de foto verbergt voor mensen die niet in diens contacten staan, worden de initialen weergegeven totdat die persoon je nummer opslaat. Zolang je blijft chatten, wordt de foto om de paar dagen opnieuw opgezocht.

## Verwijderen

- Op een gehoste Machine: tik ernaast op **Verwijderen** op je installatiepagina. Je Machine verbreekt de koppeling zelf en verwijdert wat hij voor WhatsApp heeft bewaard.
- Op je eigen computer: open WhatsApp bij **Koppelingen**, tik op **Details** en vervolgens op **Ontkoppelen**. Ontkoppel WhatsApp daarna ook op je telefoon.

## Ontkoppelen in WhatsApp

Open WhatsApp op je telefoon, ga naar Instellingen en vervolgens naar Gekoppelde apparaten. Tik op je Machine en meld hem af.
