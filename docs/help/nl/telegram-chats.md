---
title: Telegram-chats
area: connections
summary: Je Telegram-chats en kleine groepen, gelezen via een apparaat van je eigen account. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, telegram_store.py, next_actions.py
translated: 474076162fdfb5b2
---
## Wat er wordt gelezen

Je privéchats en groepen met maximaal 50 mensen, via een ingelogd apparaat van je eigen Telegram-account, zoals Telegram Desktop. Zodra je de koppeling maakt, worden de laatste 7 dagen gelezen en daarna de nieuwe berichten. Een nieuw bericht komt binnen ongeveer 15 seconden aan op je Machine.

In de [Inbox](inbox.md) betekent één vinkje dat Telegram het bericht heeft. Twee vinkjes betekenen dat iemand het heeft gelezen. In een groep kan dat elk ander lid zijn. Telegram laat geen apart vinkje zien voor bezorging.

Kanalen, bots, Opgeslagen berichten en de servicemeldingen van Telegram worden nooit gelezen. Gedempte en gearchiveerde chats worden ook overgeslagen.

Je lees- en onlinestatus blijven ongewijzigd: er wordt niets als gelezen gemarkeerd en je telefoon blijft nieuwe berichten als nieuw weergeven.

Dit staat los van [Telegram](telegram.md), waar je eigen bot je to-do's stuurt.

## Wat er kan worden verstuurd

Een tekst naar een bestaande chat, maar alleen nadat je die bij de to-do hebt goedgekeurd. Berichten worden één voor één verstuurd, met telkens een pauze ertussen.

Als een to-do via e-mail binnenkwam, maar je met die persoon op Telegram praat, laat dat dan weten in de chat bij de to-do. The Machine vindt je bestaande chat met die persoon en zet het concept om naar Telegram, zodat je het kunt controleren en versturen. Er wordt nooit een nieuwe chat gestart.

## Koppelen

1. Open **Koppelingen** in het dashboard, kies **Chat** en selecteer Telegram-chats.
2. Kies **Een QR-code scannen met Telegram op een ander apparaat**.
3. Open Telegram op je telefoon, ga naar Instellingen, Apparaten, kies **Desktopapparaat koppelen** en scan de code.
4. Als je account een cloudwachtwoord heeft, vul dat dan in wanneer daarom wordt gevraagd. Het wordt naar Telegram gestuurd en nooit opgeslagen.

Op een telefoon begint het formulier met **Een code krijgen voor je telefoonnummer**, omdat je geen QR-code kunt scannen vanaf hetzelfde scherm. Je ziet waar Telegram de code naartoe heeft gestuurd: de Telegram-app op een ander apparaat, een sms of je e-mailadres voor inloggen. Geen code? Tik op **Code opnieuw versturen**.

Op je eigen computer heb je ook een eigen Telegram-app-ID nodig. Maak er een aan op [my.telegram.org](https://my.telegram.org), onder API development tools, en vul de api_id en api_hash in het formulier in.

Of voer `assistant connect telegram` uit in een terminal en scan de code die daar verschijnt.

## Als de koppeling stopt

- **Uitgelogd bij Telegram**: Telegram heeft deze apparaatsessie beëindigd of je hebt het apparaat op je telefoon uitgelogd. Kies **Opnieuw koppelen** bij **Koppelingen**.
- **Telegram accepteert de app-ID niet meer**: Telegram accepteert de app-ID die deze Machine gebruikt niet meer. Er wordt niets gelezen of verstuurd totdat je **Opnieuw koppelen** kiest en je eigen app-ID toevoegt.

Telegram kan inlogpogingen vanuit apps zoals The Machine beperken of beëindigen.

## Profielfoto's

The Machine vraagt Telegram om profielfoto's van mensen in je Graph die er nog geen hebben, maximaal 50 per dag. Dat gebeurt via dezelfde login waarmee je chats worden gelezen, en alleen voor mensen in chats die worden gelezen. Er wordt niets naar die mensen verstuurd. Wie de profielfoto voor jou verbergt, blijft er een zonder.

## Verwijderen

Open **Koppelingen**, kies Telegram-chats en ga naar **Details**. Kies daarna **Ontkoppelen**. Je Machine logt zichzelf uit bij Telegram en verwijdert de gegevens die hij voor Telegram heeft bewaard.

Je kunt de sessie ook beëindigen op je telefoon: open Telegram, ga naar Instellingen, Apparaten, tik op The Machine en beëindig de sessie.
