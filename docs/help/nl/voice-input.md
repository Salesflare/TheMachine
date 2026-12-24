---
title: Spraakinvoer
area: cards
summary: Praat in plaats van te typen. Wat je zegt, komt in het berichtvak zodat je het kunt controleren. Er wordt niets verstuurd.
covers: voice-input
code: machine/voice/voice_input.py, machine/voice/voice_worker.py, dashboard.html
order: 7
keywords: voice, dictate, dictation, speak, talk, microphone, mic, speech, transcribe
translated: 9dc9d7a919be8e9e
---
## Praat in plaats van te typen

Tik op de microfoon in een berichtvak: de chat van een to-do, **Nieuwe to-do**, **Help** of het vak waarin je een concept bewerkt. Praat en tik daarna op het vinkje. Of houd de microfoon ingedrukt terwijl je praat en laat los als je klaar bent.

Terwijl de microfoon luistert, zie je in het vak een timer en wat er tot dan toe is verstaan. Tik op het kruisje om te stoppen zonder iets te bewaren. Een opname stopt automatisch na 2 minuten.

De tekst komt in het vak te staan op de plek van je cursor. Er wordt niets verstuurd: lees de tekst, pas aan wat je wilt en verstuur het zelf.

## Waar je stem naartoe gaat

Kies dit in **Instellingen**, onder **Algemeen** bij **Spraakinvoer**. Er staat een korte uitleg bij welke optie actief is.

- **Automatisch** (de standaard): OpenAI zet de opname om in tekst als je Machine OpenAI gebruikt (met een OpenAI-sleutel of een ChatGPT-abonnement dat audio ondersteunt). Anders doet je Machine dit zelf en verlaat de opname je Machine niet.
- **Op deze Machine**: altijd op je Machine, ook als OpenAI is ingesteld.
- **Met OpenAI**: altijd via OpenAI.

Een opname wordt verwijderd zodra de tekst beschikbaar is.

## Klaarmaken

Om spraak zelf om te zetten naar tekst, downloadt je Machine eerst op de achtergrond een spraakmodel (150 tot 500 MB), wanneer je Machine niet druk is. Ondertussen staat er in Instellingen **Wordt klaargemaakt (op de achtergrond)**. Dit gebeurt niet als OpenAI wordt gebruikt.

Tot die tijd gebruikt **Automatisch** de spraakherkenning van je browser, als die beschikbaar is. Dat staat onder het vak vermeld. Sommige browsers sturen de opname naar de maker van de browser. Als **Op deze Machine** is gekozen, wacht je opname en zie je in het vak ‘Spraak wordt klaargemaakt…’ met de resterende tijd.

## Instellingen

- **Omgezet naar tekst**: **Automatisch**, **Op deze Machine** of **Met OpenAI**.
- **Nauwkeurigheid** (alleen op je Machine): **Nauwkeuriger** werkt het best voor de meeste talen. **Sneller** is sneller, maar maakt meer fouten. Dit is de standaard op een Standard Machine.
- **Taal**: **Herkennen** werkt voor elke app-taal. Je eigen taal kiezen is iets sneller.
- **Je stem** (alleen als het experiment met stemlabels voor [De hele dag luisteren](wear-os.md#listen-all-day) is ingeschakeld): wat je Machine van je opnames heeft geleerd, zodat de notities kunnen herkennen wat je hebt gezegd. Met **Verwijderen** wordt dit vergeten.

Wil je in plaats daarvan hardop met The Machine praten? Bekijk dan [Live praten](talk-live.md).

## Als het niet werkt

Als er niets gebeurt wanneer je op de microfoon tikt, controleer dan eerst de eerste twee punten.

- **De microfoon is geblokkeerd**: geef deze site toestemming voor de microfoon in de browserinstellingen. In de telefoonapp vind je dit bij de app-machtigingen.
- **De microfoon is uitgeschakeld voor The Machine**: schakel hem in de desktopapp in via de instellingen van je computer. Op een Mac: Systeeminstellingen, Privacy en beveiliging, Microfoon.
- **Geen microfoon gevonden**: sluit er een aan en probeer het opnieuw.
- **De microfoon kon niet starten**: mogelijk gebruikt een andere app de microfoon. Sluit die app en probeer het opnieuw.
- **Kan je Machine niet bereiken**: je opname wordt bewaard en uitgeschreven zodra je Machine weer beschikbaar is. Tik op **Nu proberen** om het eerder te proberen.
- **Ik heb niets verstaan**: praat dichter bij de microfoon of iets langer.
