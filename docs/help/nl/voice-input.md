---
title: Spraakinvoer
area: cards
summary: Praat in plaats van te typen. Wat je zegt, komt in het berichtvak te staan zodat je het kunt controleren. Er wordt niets verstuurd.
covers: voice-input
code: voice_input.py, voice_worker.py, dashboard.html
order: 7
keywords: voice, dictate, dictation, speak, talk, microphone, mic, speech, transcribe
translated: 2286de272ef11d1e
---
## Praat in plaats van te typen

Tik op de microfoon in een berichtvak: de chat van een to-do, **Nieuwe to-do**, **Help** of het vak om een concept te wijzigen. Praat en tik daarna op het vinkje. Of houd de microfoon ingedrukt terwijl je praat en laat los als je klaar bent.

Terwijl er wordt geluisterd, zie je in het vak een timer en wat er tot nu toe is verstaan. Tik op het kruisje om te stoppen zonder iets te bewaren. Een opname stopt automatisch na 2 minuten.

De tekst komt in het vak te staan, op de plek van je cursor. Er wordt niets verstuurd: lees de tekst na, pas aan wat je wilt en verstuur het zelf.

## Waar je stem naartoe gaat

Kies dit via **Instellingen**, **Algemeen**, onder **Spraakinvoer**. Daar staat kort vermeld welke optie actief is.

- **Automatisch** (de standaardinstelling): OpenAI zet je spraak om naar tekst als je Machine OpenAI gebruikt (een OpenAI-sleutel of een ChatGPT-abonnement met audio). Anders doet je Machine dit zelf en verlaat de opname je Machine niet.
- **Op deze Machine**: altijd op je Machine, ook als OpenAI is ingesteld.
- **Met OpenAI**: altijd via OpenAI.

Een opname wordt verwijderd zodra de tekst klaarstaat.

## Klaarmaken

Om spraak zelf naar tekst om te zetten, downloadt je Machine eerst op de achtergrond een spraakmodel (150 tot 500 MB), wanneer het rustig is. Ondertussen staat er bij Instellingen **Bezig met voorbereiden (op de achtergrond)**. Dit gebeurt niet als OpenAI wordt gebruikt.

Tot die tijd gebruikt **Automatisch** de spraakherkenning van je browser, als die er is. Dat staat onder het vak vermeld. Sommige browsers sturen je opname naar de maker ervan. Als **Op deze Machine** is geselecteerd, wacht je opname en staat er in het vak ‘Spraakinvoer voorbereiden…’, met de resterende tijd.

## Instellingen

- **Omgezet naar tekst**: **Automatisch**, **Op deze Machine** of **Met OpenAI**.
- **Nauwkeurigheid** (alleen op je Machine): **Nauwkeuriger** werkt het best voor de meeste talen. **Sneller** is vlugger, maar maakt meer fouten. Dit is de standaardinstelling op een Standard Machine.
- **Taal**: **Herkennen** werkt voor elke app-taal. Je eigen taal kiezen is iets sneller.

Wil je in plaats daarvan hardop met The Machine praten? Bekijk [Live praten](talk-live.md).

## Als het niet werkt

- **De microfoon is geblokkeerd**: geef deze site toestemming om de microfoon te gebruiken via de instellingen van je browser. In de telefoonapp vind je dit bij de app-machtigingen.
- **De microfoon staat uit voor The Machine**: zet hem aan via de instellingen van je computer. Op een Mac: Systeeminstellingen, Privacy en beveiliging, Microfoon.
- **Geen microfoon gevonden**: sluit er een aan en probeer het opnieuw.
- **De microfoon kon niet starten**: mogelijk gebruikt een andere app de microfoon. Sluit die app en probeer het opnieuw.
- **Je Machine is niet bereikbaar**: je opname wordt bewaard en uitgeschreven zodra je Machine weer bereikbaar is. Tik op **Nu proberen** om het eerder te proberen.
- **Ik heb niets verstaan**: praat dichter bij de microfoon of praat iets langer.
