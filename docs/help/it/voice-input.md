---
title: Input vocale
area: cards
summary: Parla invece di scrivere. Quello che dici compare nella casella del messaggio, così puoi controllarlo. Non viene inviato nulla.
covers: voice-input
code: machine/voice/voice_input.py, machine/voice/voice_worker.py, dashboard.html
order: 7
keywords: voice, dictate, dictation, speak, talk, microphone, mic, speech, transcribe
translated: 9dc9d7a919be8e9e
---
## Parla invece di scrivere

Tocca il microfono nella casella di un messaggio: nella chat di un’attività, in **Nuova attività**, in **Aiuto** o nella casella per modificare una bozza. Parla, poi tocca il segno di spunta. Oppure tieni premuto il microfono mentre parli e rilascialo quando hai finito.

Mentre ascolta, la casella mostra un timer e quello che ha capito finora. Tocca la X per fermare la registrazione senza conservare nulla. La registrazione si interrompe automaticamente dopo 2 minuti.

Il testo compare nella casella, nel punto in cui si trovava il cursore. Non viene inviato nulla: leggilo, modificalo come preferisci e invialo tu.

## Dove viene elaborata la tua voce

Scegli l’opzione in **Impostazioni**, **Generale**, sotto **Input vocale**. Una breve descrizione indica quale opzione è in uso.

- **Automatico** (impostazione predefinita): OpenAI trascrive la registrazione se la tua Machine usa OpenAI (con una chiave OpenAI o un piano ChatGPT che supporta l’audio). Altrimenti, la trascrive la tua Machine e la registrazione non la lascia mai.
- **Su questa Machine**: la registrazione viene sempre elaborata sulla tua Machine, anche se OpenAI è configurato.
- **Con OpenAI**: viene sempre usato OpenAI.

La registrazione viene eliminata appena il testo è pronto.

## Preparazione

Per trascrivere la voce direttamente, la tua Machine scarica prima un modello vocale (da 150 a 500 MB) in background, quando non è impegnata. Nel frattempo, in Impostazioni compare **Preparazione in corso (in background)**. Questo passaggio non serve se usi OpenAI.

Nel frattempo, **Automatico** usa il riconoscimento vocale integrato nel browser, se disponibile, e lo indica sotto la casella. Alcuni browser inviano la registrazione al proprio produttore. Se hai scelto **Su questa Machine**, la registrazione resta in attesa e la casella mostra «Preparazione della voce…» con il tempo rimanente.

## Impostazioni

- **Trascritto**: **Automatico**, **Su questa Machine** o **Con OpenAI**.
- **Precisione** (solo sulla tua Machine): **Più preciso** offre i risultati migliori per la maggior parte delle lingue. **Più veloce** è più rapido, ma fa più errori, ed è l’impostazione predefinita su una Machine Standard.
- **Lingua**: **Rileva** funziona con tutte le lingue dell’app. Selezionare la tua lingua è un po’ più rapido.
- **La tua voce** (solo se è attivo l’esperimento delle etichette vocali per [Ascolta tutto il giorno](wear-os.md#listen-all-day)): ciò che la tua Machine ha imparato dalle tue registrazioni, per riconoscere quello che hai detto nei suoi appunti. **Elimina** la fa dimenticare.

Per parlare a voce con The Machine, consulta [Parla dal vivo](talk-live.md).

## Se non funziona

Se non succede nulla quando tocchi il microfono, inizia dai primi due punti.

- **Il microfono è bloccato**: consenti l’accesso al microfono per questo sito nelle impostazioni del browser. Nell’app per telefono, trovi l’opzione tra le autorizzazioni dell’app.
- **Il microfono è disattivato per The Machine**: nell’app desktop, attivalo nelle impostazioni del computer. Su Mac: Impostazioni di Sistema, Privacy e sicurezza, Microfono.
- **Nessun microfono trovato**: collegane uno e riprova.
- **Impossibile avviare il microfono**: potrebbe essere in uso da un’altra app. Chiudi quell’app e riprova.
- **Impossibile raggiungere la tua Machine**: la registrazione viene conservata e trascritta quando la tua Machine torna disponibile. Per riprovare prima, tocca **Prova ora**.
- **Non ho capito nulla**: avvicinati al microfono o parla un po’ più a lungo.
