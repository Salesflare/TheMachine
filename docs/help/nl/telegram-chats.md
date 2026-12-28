---
title: Telegram-chats
area: connections
summary: Je Telegram-chats en kleine groepen worden gelezen alsof het een apparaat van je eigen account is. Berichten worden alleen verstuurd nadat je ze hebt goedgekeurd.
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, machine/chat_stores/telegram_store.py, next_actions.py
translated: c816861f7d1c3928
---
## Wat er wordt gelezen

Je privéchats en groepen met maximaal 50 personen, als ingelogd apparaat van je eigen Telegram-account, net als Telegram Desktop. Zodra je koppelt, leest The Machine de afgelopen 7 dagen en daarna nieuwe berichten, ook berichten die binnenkwamen terwijl je Machine uit stond. Een nieuw bericht staat binnen ongeveer 15 seconden op je Machine.

In de [Inbox](inbox.md) betekent één vinkje dat Telegram het bericht heeft. Twee vinkjes betekenen dat iemand het heeft gelezen. In een groep kan dat elk ander groepslid zijn. Telegram toont geen apart vinkje voor bezorging.

The Machine leest nooit kanalen, bots, Saved Messages of serviceberichten van Telegram zelf. Chats met dempen en gearchiveerde chats worden ook overgeslagen.

Je lees- en onlinestatus blijven ongewijzigd: niets wordt als gelezen gemarkeerd en nieuwe berichten blijven op je telefoon als nieuw staan.

Dit staat los van [Telegram](telegram.md), waar je eigen bot je to-do's stuurt.

## Wat er kan worden verstuurd

Een tekst naar een bestaande chat, maar alleen nadat je die bij de to-do hebt goedgekeurd. Berichten worden één voor één verstuurd, met telkens een korte pauze ertussen.

Kwam een to-do binnen via e-mail, maar praat je met die persoon op Telegram? Zeg dat dan in de chat van de to-do. The Machine zoekt de bestaande chat met die persoon en zet het concept om naar Telegram, zodat je het kunt controleren en versturen. The Machine begint nooit een nieuwe chat.

Beweeg de aanwijzer over een bericht of houd het ingedrukt om vanuit je gekoppelde Telegram-account een reactie te plaatsen. Kies dezelfde emoji opnieuw om die te verwijderen, of kies een andere om die te vervangen. De chat kan beperken welke emoji's zijn toegestaan.

## Koppelen

1. Open in het dashboard **Koppelingen**, daarna **Chat**, en kies Telegram-chats.
2. Kies **Een QR-code scannen met Telegram op een ander apparaat**.
3. Open op je telefoon Telegram, ga naar Settings, Devices, kies **Link Desktop Device** en scan de code.
4. Heeft je account een cloudwachtwoord? Voer het dan in wanneer daarom wordt gevraagd. Het wordt naar Telegram verstuurd en nooit opgeslagen.

Op een telefoon staat **Een code aanvragen voor je telefoonnummer** bovenaan, omdat je geen QR-code kunt scannen vanaf hetzelfde scherm. Er staat bij waar Telegram de code naartoe heeft gestuurd: naar je Telegram-app op een ander apparaat, via een sms of naar je login-e-mailadres. Geen code ontvangen? Druk op **Code opnieuw versturen**.

Op je eigen computer heb je ook een eigen Telegram-app-ID nodig. Maak er een aan op [my.telegram.org](https://my.telegram.org), onder API development tools, en vul de App ID (api_id) en App hash (api_hash) in het formulier in.

Of voer `assistant connect telegram` uit in een terminal en scan de code die daar verschijnt.

## Als de verbinding wegvalt

- **Uitgelogd bij Telegram**: Telegram heeft deze apparaatsessie beëindigd, of je hebt het apparaat uitgelogd op je telefoon. Druk op **Opnieuw koppelen** bij **Koppelingen**.
- **Telegram accepteert de app-ID niet meer**: Telegram accepteert de app-ID die deze Machine gebruikt niet meer. Er wordt niets gelezen of verstuurd totdat je op **Opnieuw koppelen** drukt en een eigen app-ID toevoegt.

Telegram kan inloggen vanuit apps zoals The Machine beperken of beëindigen.

## Profielfoto's

The Machine vraagt Telegram om profielfoto's van mensen in je Graph die er nog geen hebben. Dat gebeurt via dezelfde login waarmee je chats worden gelezen, voor maximaal 50 mensen per dag en alleen voor mensen in chats die The Machine leest. Er wordt niets naar hen verstuurd. Mensen die hun foto voor jou verbergen, blijven zonder foto.

## Ontkoppelen

Open bij **Koppelingen** de Telegram-chats, kies **Details** en daarna **Ontkoppelen**. Je Machine logt zichzelf uit bij Telegram en verwijdert wat het voor Telegram heeft bewaard.

Je kunt de sessie ook beëindigen op je telefoon: open Telegram, ga naar Settings, Devices, tik op The Machine en beëindig de sessie.
