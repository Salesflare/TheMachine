---
title: Telegram
area: connections
summary: Ontvang je to-do's op Telegram, met dezelfde knoppen als op het dashboard. Je kunt The Machine er ook alles vragen. Optioneel.
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_shared.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Use a bot of your own, Add my bot, Add more any time, Disconnect Telegram
translated: 9f76a3bde95a2b41
---
## Wat het doet

Ontvang je to-do's binnen je [werkuren](work-hours.md) op Telegram. Bij elke to-do staan dezelfde knoppen als op het dashboard: **Doe het**, **Snooze**, **Wijzigingen vragen**, **Als gedaan markeren**, **Niet nodig** en **Versturen** voor een klaargezet bericht. Zie [Telegram-chats](telegram-chats.md) als je wilt dat The Machine je Telegram-chats leest.

Dit is optioneel: de telefoonapp stuurt dezelfde to-do's als meldingen.

## Wat het kan versturen

Alleen berichten aan jou. Voor een bericht aan iemand anders moet je de to-do nog steeds goedkeuren.

## Koppelen

Je hoeft niets aan te maken of te kopiëren: The Machine heeft een bot voor iedereen.

1. Druk onder **Instellingen** en **Meldingen** naast Telegram op **Koppelen**. Telegram opent de bot van The Machine.
2. Druk daar binnen 10 minuten op **Start**.
3. Controleer de naam onder Instellingen. Is die niet van jou? Druk dan op **Ongedaan maken**.

Op een gehoste Machine staat **Koppelen** ook op je installatiepagina. Gebruik je je eigen computer, [koppel je Machine dan eerst aan een account](friends.md#a-machine-on-your-own-computer). Zie je daar geen **Koppelen**? Dan moet je Machine misschien nog worden bijgewerkt. Een eigen bot werkt in beide gevallen.

Je kunt één Telegram-account aan één Machine koppelen. Koppel je het aan een andere Machine, dan worden er geen berichten meer naar de eerste Machine gestuurd.

De bot van The Machine stuurt je berichten via onze servers door. Wat je verstuurt, wordt versleuteld voor je eigen Machine en verwijderd zodra je Machine het heeft, uiterlijk na 24 uur. Wat je Machine naar je stuurt, wordt doorgestuurd en niet bewaard. Staat je Machine uit, dan laat de bot weten dat je bericht in de wachtrij staat. Met een eigen bot gaan berichten rechtstreeks van je Machine naar Telegram. Telegram kan berichten aan en van elke bot lezen.

## Overstappen van een eigen bot

Je eigen bot blijft werken en er verandert niets totdat je daar zelf voor kiest. Druk naast Telegram onder **Instellingen** en **Meldingen** op **De bot van The Machine gebruiken** en daarna op **Start** om over te stappen. Staat daar een knop **Koppelen** in Telegram? Druk daar dan op.

Daarna komen nieuwe to-do's binnen via de bot van The Machine. De nieuwste berichten in je oude bot krijgen een link naar het dashboard in plaats van knoppen. Met **Ongedaan maken** kun je binnen de eerste 10 minuten teruggaan naar je oude bot. Daarna zet je de bot van The Machine uit met **Ontkoppelen**. Je kunt je eigen bot daarna weer toevoegen met de token.

## Gebruik liever een eigen bot

Op een gehoste Machine:

1. Stuur in Telegram een bericht naar @BotFather en stuur /newbot. Kopieer de token die je krijgt.
2. Open Telegram op je installatiepagina onder **Op elk moment meer toevoegen** en kies **Een eigen bot gebruiken**. Plak de token en druk op **Mijn bot toevoegen**.

Je kunt de bot toevoegen wanneer je wilt.

Op je eigen computer vraagt het installatieprogramma erom, of voer `assistant telegram on` uit met je Telegram-gebruikers-ID.

## Wat dit verandert in je OpenClaw

Alleen op je eigen computer en alleen zolang je to-do's via de bot van OpenClaw binnenkomen. De installer stelt eenmalig twee dingen in OpenClaw in, als je die zelf nog niet had ingesteld, en laat dat weten:

- Voorvertoningen van links uit (`channels.telegram.linkPreview`). Anders opent Telegram zelf de eerste link in een bericht, voordat je erop tikt.
- Een notitie van welk bericht een antwoord kreeg (`logging.audit.messages`), als je [Machine-status](gateway-log.md) hebt gekoppeld. Die blijft op je computer en bevat niet de berichttekst. Zo weet je dat een bericht onbeantwoord is gebleven.

Je kunt dit altijd terugzetten. The Machine stelt deze instellingen dan niet opnieuw in. Met een bot die alleen The Machine gebruikt (hieronder) heeft hij ze niet nodig en stelt hij ze ook niet in.

## Geef je to-do's een eigen bot

Zodra Telegram via de bot van OpenClaw is ingeschakeld, kan The Machine een bot krijgen die alleen hij gebruikt. De knoppen werken dan altijd en je kunt ook met een spraakbericht reageren op **Wijzigingen vragen**.

1. Stuur in Telegram een bericht naar @BotFather en stuur /newbot. Kopieer de token die je krijgt.
2. Druk onder **Instellingen** en **Meldingen** naast Telegram op **Instellen** of **Een eigen bot gebruiken**. Plak de token en druk op **Koppelen**.
3. Druk op **Telegram openen** en daarna op Start in de nieuwe bot. Alleen jij kunt dit doen: je bot reageert op niemand anders.

Vanaf dat moment ontvang je nieuwe to-do's, herinneringen en vragen daar. De nieuwste berichten in de oude bot krijgen een link naar het dashboard in plaats van knoppen. Je hoeft verder niets aan te passen in @BotFather.

## Vraag de bot alles

Typ of spreek in de bot van The Machine of je eigen bot wat je wilt weten, bijvoorbeeld: “Wat heb ik Sam beloofd?” Hij doorzoekt je berichten, meetings, personen en to-do's.

- Werk wordt meteen een to-do: "Schrijf Sam dat vrijdag goed is." Het resultaat krijg je terug in Telegram. Er wordt niets verstuurd zonder jouw akkoord.
- Foto's en bestanden: stuur er een mee met je vraag, of stuur een bericht door en zeg wat je ermee wilt doen.
- Stickers: stuur een hart als sticker of gewoon als emoji en je krijgt een sticker uit zijn eigen robotpakket terug. Of vraag er een: “Stuur me een feeststicker.” Als hij geen passende sticker vindt, of als je er een stuurt terwijl hij op een antwoord wacht, komt die in de chat terecht. Een 👍 die je typt, kan daar als je ja gelden; een sticker nooit.
- Reacties, tijdens de test beschikbaar voor een deel van de gebruikers: reageer op een antwoord en je ziet die reactie ook in de app. Reageer je op een vraag, dan geldt je reactie als antwoord. Wat je in de app toevoegt, is niet zichtbaar in Telegram. Zie [Reageren met een emoji](main-chat.md#react-with-an-emoji).
- Als je Machine opnieuw opstart of Telegram offline is, krijg je het antwoord zodra alles weer werkt. Is een antwoord onderweg afgebroken, dan laat je Machine weten dat het je mogelijk niet heeft bereikt.
- Typ gewoon iets om verder te gaan. Het is hetzelfde gesprek als in [Chat](main-chat.md) in de app en blijft daar staan totdat je het verwijdert. Stuur /new om opnieuw te beginnen.

Voorbeelden van wat je kunt vragen: [Stel The Machine vragen in Slack en Telegram](ask-in-chat.md).

Met **Ontkoppelen** op dezelfde plek ga je terug naar de oude bot en verwijder je de token van je Machine.

## Verwijderen

- De bot van The Machine: druk naast Telegram onder **Instellingen** en **Meldingen** op **Ontkoppelen**, of stuur /disconnect naar de bot.
- Je eigen bot op een gehoste Machine: druk op je installatiepagina op **Telegram ontkoppelen**. Je bot en de token worden van je Machine verwijderd.
- Je eigen bot op je eigen computer: `assistant telegram off`. Voeg `--remove-bot` toe om de bot ook te verwijderen.

## Verwijder je eigen bot in Telegram

Stuur @BotFather een bericht, stuur /deletebot en kies je bot.
