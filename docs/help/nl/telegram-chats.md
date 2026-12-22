---
title: Telegram-chats
area: connections
summary: Je Telegram-chats en kleine groepen, gelezen via een apparaat dat is ingelogd op je eigen account. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, telegram_store.py, next_actions.py
translated: f7bce3034a1358aa
---
## Wat wordt gelezen

Je privéchats en groepen met maximaal 50 mensen, via een apparaat dat is ingelogd op je eigen Telegram-account, net als Telegram Desktop. Bij het koppelen worden de afgelopen 7 dagen gelezen, daarna de nieuwe berichten. Een nieuw bericht komt binnen ongeveer 15 seconden aan op je Machine.

In de [Inbox](inbox.md) betekent één vinkje dat Telegram het bericht heeft. Twee vinkjes betekenen dat iemand het heeft gelezen. In een groep kan dat elk ander lid zijn. Telegram toont geen apart vinkje voor bezorging.

Kanalen, bots, Opgeslagen berichten en serviceberichten van Telegram worden nooit gelezen. Gedempte en gearchiveerde chats worden ook overgeslagen.

Je lees- en onlinestatus blijven ongemoeid: er wordt niets als gelezen gemarkeerd en nieuwe berichten blijven op je telefoon als nieuw staan.

Dit staat los van [Telegram](telegram.md), waar je eigen bot je to-do's stuurt.

## Wat het kan versturen

Een tekst in een bestaande chat, alleen nadat je die bij de to-do hebt goedgekeurd. Berichten worden één voor één verstuurd, met telkens een pauze ertussen.

Kwam een to-do binnen via e-mail, maar praat je met die persoon op Telegram? Vertel dat dan in de chat van de to-do. The Machine zoekt je bestaande chat met die persoon en zet het concept om naar Telegram, zodat je het kunt controleren en versturen. Er wordt nooit een nieuwe chat gestart.

Beweeg de muisaanwijzer over een bericht of houd het ingedrukt om met je gekoppelde Telegram-account te reageren. Kies dezelfde emoji opnieuw om die te verwijderen, of kies een andere om die te vervangen. De chat kan beperken welke emoji's zijn toegestaan.

## Koppelen

1. Open in het dashboard **Koppelingen**, daarna **Chat**, en kies Telegram-chats.
2. Kies **Scan een QR-code met Telegram op een ander apparaat**.
3. Open op je telefoon Telegram, ga naar Instellingen, Apparaten, kies **Desktopapparaat koppelen** en scan de code.
4. Voer het wachtwoord voor de cloud in als je account dat heeft. Het wordt naar Telegram gestuurd en nooit opgeslagen.

Op een telefoon staat **Een code voor je telefoonnummer aanvragen** bovenaan het formulier, omdat je vanaf hetzelfde scherm geen QR-code kunt scannen. Er staat bij waar Telegram de code naartoe heeft gestuurd: je Telegram-app op een ander apparaat, een sms of je login-e-mailadres. Geen code ontvangen? Druk op **Code opnieuw versturen**.

Op je eigen computer heb je ook een eigen Telegram-app-ID nodig. Maak er een aan op [my.telegram.org](https://my.telegram.org), onder API development tools, en vul de App ID (api_id) en App hash (api_hash) in het formulier in.

Of voer `assistant connect telegram` uit in een terminal en scan de code die daar wordt getoond.

## Als de verbinding wordt verbroken

- **Uitgelogd bij Telegram**: Telegram heeft de login op dit apparaat beëindigd, of je hebt dit apparaat uitgelogd op je telefoon. Druk op **Opnieuw koppelen** bij **Koppelingen**.
- **Telegram accepteert de app-ID niet meer**: Telegram accepteert de app-ID die deze Machine gebruikt niet meer. Er wordt niets gelezen of verstuurd totdat je op **Opnieuw koppelen** drukt en je eigen app-ID toevoegt.

Telegram kan logins vanuit apps zoals The Machine beperken of beëindigen.

## Profielfoto's

The Machine vraagt Telegram om profielfoto's van mensen in je Graph die er geen hebben, maximaal 50 per dag. Dit gebeurt via dezelfde login waarmee je chats worden gelezen, en alleen voor mensen in chats die worden gelezen. Er wordt niets naar hen verstuurd. Wie de foto voor jou verbergt, blijft zonder foto.

## Verwijderen

Open **Koppelingen**, open Telegram-chats en kies **Details**. Kies daarna **Ontkoppelen**. Je Machine logt uit bij Telegram en verwijdert alles wat hij voor Telegram heeft bewaard.

Je kunt de sessie ook op je telefoon beëindigen: open Telegram, ga naar Instellingen, Apparaten, tik op The Machine en beëindig de sessie.
