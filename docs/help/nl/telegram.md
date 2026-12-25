---
title: Telegram
area: connections
summary: Ontvang je to-do's op Telegram via je eigen bot, met dezelfde knoppen als op het dashboard. Je kunt de bot ook alles vragen. Optioneel.
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Add my bot, Add more any time, Disconnect Telegram
translated: c3f57d1bec794d67
---
## Wat het doet

Ontvang je to-do's op Telegram via je eigen bot, binnen je [werkuren](work-hours.md). Bij elke to-do staan de knoppen van het dashboard: **Doe het**, **Snoozen**, **Wijzigingen vragen**, **Als gedaan markeren**, **Niet nodig** en **Versturen** voor een voorbereid bericht. Wil je dat The Machine in plaats daarvan je Telegram-chats leest? Bekijk dan [Telegram-chats](telegram-chats.md).

Het is optioneel: de app op je telefoon stuurt dezelfde to-do's als meldingen.

## Wat het kan versturen

Alleen berichten aan jou, via je eigen bot. Voor een bericht aan iemand anders moet je de to-do nog steeds goedkeuren.

## Koppelen

Op een gehoste Machine:

1. Stuur in Telegram een bericht naar @BotFather en stuur /newbot. Kopieer het token dat je krijgt.
2. Open op je installatiepagina onder **Voeg altijd meer toe** Telegram, plak het token en druk op **Mijn bot toevoegen**.

Je kunt dit op elk moment doen.

Op je eigen computer vraagt het installatieprogramma om het token. Je kunt ook `assistant telegram on` uitvoeren met je Telegram-gebruikers-ID.

## Geef je to-do's een eigen bot

Zodra Telegram is ingeschakeld, kan The Machine een bot hebben die alleen hij gebruikt. De knoppen werken dan altijd en je kunt ook met een spraakbericht reageren op **Wijzigingen vragen**.

1. Stuur in Telegram een bericht naar @BotFather en stuur /newbot. Kopieer het token dat je krijgt.
2. Ga in Instellingen naar **Meldingen**. Druk naast Telegram op **Instellen**, plak het token en druk op **Koppelen**.
3. Druk op **Telegram openen** en daarna op Start in de nieuwe bot. Alleen jij kunt dit doen: de bot antwoordt niemand anders.

Vanaf dat moment ontvang je daar nieuwe to-do's, herinneringen en vragen. In plaats van knoppen krijgen de nieuwste berichten in de oude bot een link naar het dashboard. Je hoeft verder niets te wijzigen bij @BotFather.

## Vraag het wat je wilt

Schrijf of spreek in die bot om te vragen wat je wilt weten, bijvoorbeeld: ‘Wat heb ik Sam beloofd?’ De bot zoekt in je berichten, meetings, mensen en to-do's.

- Werk wordt meteen een to-do en direct opgepakt: ‘Schrijf Sam dat vrijdag goed uitkomt.’ Je krijgt het resultaat terug in Telegram. Er wordt niets verstuurd zonder jouw akkoord.
- Foto's en bestanden: stuur er een mee met je vraag, of stuur een bericht door en vertel wat ermee moet gebeuren.
- Wil je verdergaan, schrijf dan gewoon iets. De bot onthoudt de laatste berichten een week lang. Stuur /new om opnieuw te beginnen.

Met **Ontkoppelen** op dezelfde plek ga je terug naar de oude bot en verwijder je het token van je Machine.

## Verwijderen

- Op een gehoste Machine: druk op **Ontkoppelen** op je installatiepagina. Je bot en het bijbehorende token worden van je Machine verwijderd.
- Op je eigen computer: `assistant telegram off`. Voeg `--remove-bot` toe om de bot ook te vergeten.

## De bot verwijderen in Telegram

Stuur @BotFather een bericht, stuur /deletebot en kies je bot.
