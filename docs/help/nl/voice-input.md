---
title: Spraakinvoer
area: cards
summary: Praat in plaats van te typen. Wat je zegt, komt in het berichtveld te staan zodat je het kunt controleren. Er wordt niets verstuurd.
covers: voice-input
code: voice_input.py, voice_worker.py, dashboard.html
order: 7
keywords: voice, dictate, dictation, speak, talk, microphone, mic, speech, transcribe
translated: e1ae832497bfb5fc
---
## Praat in plaats van te typen

Tik op de microfoon in een berichtveld: de chat van een to-do, **Nieuwe to-do**, **Help** of het veld waarin je een concept wilt aanpassen. Praat en tik daarna op het vinkje. Je kunt ook de microfoon ingedrukt houden terwijl je praat en loslaten als je klaar bent.

Terwijl de microfoon luistert, zie je in het veld een timer en wat hij tot nu toe heeft verstaan. Tik op het kruisje om te stoppen zonder iets te bewaren. Een opname stopt vanzelf na 2 minuten.

De tekst verschijnt in het veld op de plek van je cursor. Er wordt niets verstuurd. Lees de tekst na, pas aan wat je wilt en verstuur het zelf.

## Waar je stem naartoe gaat

Kies de optie in **Instellingen**, **Algemeen**, onder **Spraakinvoer**. Daar staat kort vermeld welke optie actief is.

- **Automatisch** (de standaard): OpenAI zet je spraak om in tekst als je Machine OpenAI gebruikt (een OpenAI-sleutel of een ChatGPT-abonnement met audio). Anders doet je Machine dat zelf en verlaat de opname je Machine niet.
- **Op deze Machine**: altijd op je Machine, ook als OpenAI is ingesteld.
- **Met OpenAI**: altijd via OpenAI.

Een opname wordt verwijderd zodra de tekst klaar is.

## Klaarmaken

Om spraak zelf naar tekst om te zetten, downloadt je Machine eerst op de achtergrond een spraakmodel (150 tot 500 MB), wanneer het rustig is. In de tussentijd staat er **Klaarmaken (op de achtergrond)** in de instellingen. Dit gebeurt niet als OpenAI wordt gebruikt.

Tot die tijd gebruikt **Automatisch** de spraakherkenning van je browser, als die beschikbaar is. Dat staat onder het veld. Sommige browsers sturen je opname naar de maker van de browser. Als **Op deze Machine** is gekozen, wacht je opname en toont het veld ‘Spraak wordt klaargemaakt…’ met de resterende tijd.

## Instellingen

- **Omgezet naar tekst**: **Automatisch**, **Op deze Machine** of **Met OpenAI**.
- **Nauwkeurigheid** (alleen op je Machine): **Nauwkeuriger** werkt het best voor de meeste talen. **Sneller** werkt vlotter, maar maakt meer fouten. Dit is de standaardinstelling op een Standard Machine.
- **Taal**: **Herkennen** werkt voor elke app-taal. Als je je taal kiest, gaat het iets sneller.
- **Je stem** (alleen met het experiment met stemlabels voor [Luister de hele dag](wear-os.md#listen-all-day) ingeschakeld): wat je Machine van je fragmenten heeft geleerd, zodat zijn notities kunnen aangeven wat je hebt gezegd. Met **Verwijderen** vergeet hij dit.

Wil je in plaats daarvan hardop met The Machine praten? Bekijk dan [Live praten](talk-live.md).

## Als het niet werkt

Gebeurt er niets als je op de microfoon tikt? Begin dan met de eerste twee punten.

- **De microfoon is geblokkeerd**: geef deze site toestemming om de microfoon te gebruiken in de instellingen van je browser. In de telefoonapp vind je dit bij de app-machtigingen.
- **De microfoon is uitgeschakeld voor The Machine**: schakel hem in de desktopapp in via de instellingen van je computer. Op een Mac: Systeeminstellingen, Privacy en beveiliging, Microfoon.
- **Geen microfoon gevonden**: sluit er een aan en probeer het opnieuw.
- **De microfoon kon niet starten**: mogelijk gebruikt een andere app de microfoon. Sluit die app en probeer het opnieuw.
- **Je Machine is niet bereikbaar**: je opname wordt bewaard en uitgeschreven zodra je Machine weer beschikbaar is. Tik op **Nu proberen** om het eerder te proberen.
- **Ik heb niets verstaan**: praat dichter bij de microfoon of praat iets langer.
