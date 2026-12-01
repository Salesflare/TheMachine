---
title: Input vocale
area: cards
summary: Parla invece di digitare. Quello che dici compare nella casella del messaggio, così puoi controllarlo. Non viene inviato nulla.
covers: voice-input
code: voice_input.py, voice_worker.py, dashboard.html
order: 7
keywords: voice, dictate, dictation, speak, talk, microphone, mic, speech, transcribe
translated: 2286de272ef11d1e
---
## Parla invece di digitare

Tocca il microfono in una casella del messaggio: la chat di un’attività, **Nuova attività**, **Aiuto** o la casella per modificare una bozza. Parla, poi tocca il segno di spunta. Oppure tieni premuto il microfono mentre parli e rilascialo quando hai finito.

Mentre ascolta, la casella mostra un timer e quello che ha sentito finora. Tocca la X per interrompere senza conservare nulla. La registrazione si interrompe automaticamente dopo 2 minuti.

Il testo compare nella casella, nel punto in cui si trovava il cursore. Non viene inviato nulla: leggilo, apporta le modifiche che vuoi e invialo tu.

## Dove va la tua voce

Scegli l’opzione in **Impostazioni**, **Generale**, sotto **Input vocale**. Una breve nota indica quale opzione è attiva.

- **Automatico** (l’opzione predefinita): OpenAI lo trascrive quando la tua Machine usa OpenAI (con una chiave OpenAI o un piano ChatGPT che consente l’uso dell’audio). Altrimenti, lo trascrive direttamente la tua Machine e la registrazione non la lascia mai.
- **Su questa Machine**: la trascrizione avviene sempre sulla tua Machine, anche quando OpenAI è configurato.
- **Con OpenAI**: la trascrizione avviene sempre con OpenAI.

La registrazione viene eliminata non appena il testo è pronto.

## Preparazione

Per trascrivere la voce direttamente, la tua Machine prima scarica un modello vocale (da 150 a 500 MB) in background, quando non è impegnata. Nel frattempo, nelle impostazioni compare **Preparazione in corso (in background)**. Se usi OpenAI, il download non è necessario.

Nel frattempo, **Automatico** usa il riconoscimento vocale integrato nel browser, se disponibile, e lo indica sotto la casella. Alcuni browser inviano l’audio al produttore. Se scegli **Su questa Machine**, la registrazione resta in attesa e nella casella compare «Preparazione dell’input vocale…» con il tempo rimanente.

## Impostazioni

- **Trascritto**: **Automatico**, **Su questa Machine** o **Con OpenAI**.
- **Precisione** (solo sulla tua Machine): **Più preciso** funziona meglio per la maggior parte delle lingue. **Più veloce** è più rapido, ma fa più errori. È l’opzione predefinita sulle Machine standard.
- **Lingua**: **Rileva** funziona con tutte le lingue dell’app. Scegliere la tua lingua è un po’ più rapido.

Per parlare ad alta voce con The Machine, consulta [Parla dal vivo](talk-live.md).

## Se non funziona

- **Il microfono è bloccato**: consenti l’accesso al microfono per questo sito nelle impostazioni del browser. Nell’app per telefono, l’opzione si trova tra le autorizzazioni dell’app.
- **Il microfono è disattivato per The Machine**: nell’app desktop, attivalo nelle impostazioni del computer. Su Mac: Impostazioni di Sistema, Privacy e sicurezza, Microfono.
- **Microfono non trovato**: collegane uno e riprova.
- **Impossibile avviare il microfono**: potrebbe essere in uso da un’altra app. Chiudi quell’app e riprova.
- **Impossibile raggiungere la tua Machine**: la registrazione viene conservata e trascritta quando la tua Machine torna disponibile. Per riprovare prima, tocca **Prova ora**.
- **Non ho sentito nulla**: avvicinati al microfono o parla un po’ più a lungo.
