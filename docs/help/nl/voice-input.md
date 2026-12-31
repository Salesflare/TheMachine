---
title: Spraakinvoer
area: cards
summary: Praat in plaats van te typen. Wat je zegt, verschijnt in het berichtveld zodat je het kunt controleren. Er wordt niets verstuurd.
covers: voice-input
code: machine/voice/voice_input.py, machine/voice/voice_worker.py, dashboard.html
order: 7
keywords: voice, dictate, dictation, speak, talk, microphone, mic, speech, transcribe
translated: 2643a776bdb3c086
---
## Praat in plaats van te typen

Tik op de microfoon in een berichtveld: de chat bij een to-do, **Nieuwe to-do**, **Help** of het veld waarin je een concept wijzigt. Praat en tik daarna op het vinkje. Of houd de microfoon ingedrukt terwijl je praat en laat los als je klaar bent.

Terwijl er wordt geluisterd, zie je in het veld een timer en wat er tot dan toe is verstaan. Tik op het kruisje om te stoppen zonder iets te bewaren. Een opname stopt automatisch na 2 minuten.

De tekst verschijnt in het veld, op de plek waar je cursor stond. Er wordt niets verstuurd: lees de tekst na, pas aan wat je wilt en verstuur hem zelf.

## Waar je stem naartoe gaat

Kies dit bij **Instellingen**, **Algemeen**, onder **Spraakinvoer**. Daar staat kort welke optie actief is.

- **Automatisch** (de standaard): OpenAI zet je spraak om naar tekst als je Machine OpenAI gebruikt (een OpenAI-sleutel of een ChatGPT-abonnement met audio). Anders doet je Machine dit zelf en verlaat de opname je Machine niet.
- **Met Microsoft Azure**: op een gehoste Machine zonder OpenAI, of met je eigen Azure-sleutel voor live spraakchat, kan **Automatisch** je één keer vragen of wat je zegt naar Microsoft Azure mag worden gestuurd om naar tekst om te zetten. We bewaren het geluid niet. Spraakberichten naar je eigen Telegram-bot en WhatsApp-spraakberichten gaan dan ook via Microsoft Azure, tot 300 minuten per maand. Daarna zet je Machine ze zelf om tot de 1e. Met je eigen sleutel geldt die limiet niet. Kies **Op deze Machine houden** en er wordt niets naar Microsoft Azure gestuurd. [De hele dag luisteren](wear-os.md#listen-all-day) doet dit nooit.
- **Op deze Machine**: altijd op je Machine, ook als OpenAI is ingesteld. Dit geldt ook voor spraakberichten naar [je eigen Telegram-bot](telegram.md).
- **Met OpenAI**: altijd via OpenAI.

Zonder OpenClaw wordt eerst een spraak-naar-tekstmodel gebruikt dat je hebt opgegeven voor je eigen AI-adres, zodra het een korte testopname heeft uitgeschreven. Een ChatGPT-abonnement alleen is daarvoor niet genoeg, dus doet je Machine het zelf.

Een opname wordt verwijderd zodra de tekst klaar is.

## Klaarmaken

Om spraak zelf naar tekst om te zetten, downloadt je Machine eerst op de achtergrond een spraakmodel (40 tot 500 MB), wanneer hij even niets te doen heeft. Instellingen toont intussen **Bezig met klaarmaken (op de achtergrond)**. Dit gebeurt niet als OpenAI wordt gebruikt.

Tot die tijd gebruikt **Automatisch** de spraakherkenning van je browser, als die beschikbaar is. Dat staat dan onder het veld. Sommige browsers sturen je opname naar de maker van de browser. Als **Op deze Machine** is geselecteerd, wacht je opname en toont het veld "Spraak wordt klaargemaakt…" met de resterende tijd.

## Instellingen

- **Omgezet naar tekst**: **Automatisch**, **Op deze Machine** of **Met OpenAI**.
- **Nauwkeurigheid** (op je Machine, als er meer dan één model beschikbaar is): **Nauwkeuriger** werkt het best voor de meeste talen. **Sneller** gaat sneller, maar maakt meer fouten. Dit is de standaardinstelling op een Machine met beveiligingsniveau Standaard.
- **Taal**: **Herkennen** werkt voor elke apptaal. Je eigen taal kiezen is iets sneller.
- **Je stem** (alleen als het experiment met spraaklabels voor [De hele dag luisteren](wear-os.md#listen-all-day) aanstaat): wat je Machine uit je fragmenten heeft geleerd, zodat zijn notities kunnen aangeven wat jij hebt gezegd. Met **Verwijderen** wist je dit.

Wil je in plaats daarvan hardop met The Machine praten? Bekijk dan [Live praten](talk-live.md).

## Als het niet werkt

Gebeur er niets als je op de microfoon tikt? Begin dan met de eerste twee punten.

- **De microfoon is geblokkeerd**: geef deze site toestemming voor de microfoon in de instellingen van je browser. In de telefoonapp vind je dit bij de appmachtigingen.
- **De microfoon staat uit voor The Machine**: zet hem aan in de instellingen van je computer. Op een Mac: Systeeminstellingen, Privacy en beveiliging, Microfoon.
- **Geen microfoon gevonden**: sluit er een aan en probeer het opnieuw.
- **De microfoon kon niet starten**: mogelijk gebruikt een andere app de microfoon. Sluit die app en probeer het opnieuw.
- **Je Machine is niet bereikbaar**: je opname wordt bewaard en uitgeschreven zodra je Machine weer beschikbaar is. Tik op **Nu proberen** om het eerder te proberen.
- **Ik heb niets verstaan**: praat dichter bij de microfoon of iets langer.
