---
title: Input vocale
area: cards
summary: Parla invece di digitare. Quello che dici compare nel campo del messaggio, così puoi controllarlo. Non viene inviato nulla.
covers: voice-input
code: voice_input.py, voice_worker.py, dashboard.html
order: 7
keywords: voice, dictate, dictation, speak, talk, microphone, mic, speech, transcribe
translated: e1ae832497bfb5fc
---
## Parla invece di digitare

Tocca il microfono nel campo del messaggio: nella chat di un’attività, in **Nuova attività**, in **Aiuto** o nel campo per modificare una bozza. Parla, poi tocca il segno di spunta. Oppure tieni premuto il microfono mentre parli e rilascialo quando hai finito.

Mentre ascolta, nel campo compaiono un timer e le parole riconosciute fino a quel momento. Tocca la X per fermare la registrazione senza salvare nulla. La registrazione si interrompe automaticamente dopo 2 minuti.

Il testo compare nel campo, nel punto in cui si trovava il cursore. Non viene inviato nulla: leggilo, modifica quello che vuoi e invialo tu.

## Dove viene elaborata la voce

Scegli l’opzione in **Impostazioni**, **Generale**, nella sezione **Input vocale**. Una breve nota indica quale opzione è in uso.

- **Automatico** (impostazione predefinita): OpenAI trascrive la registrazione quando la tua Machine usa OpenAI (con una chiave OpenAI o un piano ChatGPT che supporta l’audio). Altrimenti, la tua Machine la trascrive e la registrazione non la lascia mai.
- **Su questa Machine**: la registrazione viene sempre trascritta sulla tua Machine, anche quando OpenAI è configurato.
- **Con OpenAI**: la registrazione viene sempre trascritta da OpenAI.

La registrazione viene eliminata non appena il testo è pronto.

## Preparazione

Per trascrivere la voce direttamente, la tua Machine scarica prima un modello vocale (da 150 a 500 MB) in background, quando non è in uso. Nel frattempo, in Impostazioni compare **Preparazione in corso (in background)**. Il download non è necessario quando usi OpenAI.

Fino a quel momento, **Automatico** usa il riconoscimento vocale integrato nel browser, se disponibile, e lo indica sotto il campo. Alcuni browser inviano l’audio al produttore. Se scegli **Su questa Machine**, la registrazione resta in attesa e nel campo compare «Preparazione dell’input vocale…» con il tempo rimanente.

## Impostazioni

- **Trascritto**: **Automatico**, **Su questa Machine** o **Con OpenAI**.
- **Precisione** (solo sulla tua Machine): **Più preciso** funziona meglio per la maggior parte delle lingue. **Più veloce** è più rapido, ma commette più errori, ed è l’impostazione predefinita su una Standard Machine.
- **Lingua**: **Rileva** funziona con tutte le lingue dell’app. Selezionare la tua lingua è un po’ più veloce.
- **La tua voce** (disponibile solo con l’esperimento delle etichette vocali attivato per [Ascolta tutto il giorno](wear-os.md#listen-all-day)): ciò che la tua Machine ha imparato dalle tue registrazioni, per poter indicare nelle note quello che hai detto. **Elimina** cancella queste informazioni.

Per parlare ad alta voce con The Machine, consulta [Conversazione dal vivo](talk-live.md).

## Se non funziona

Se non succede nulla quando tocchi il microfono, controlla prima i primi due punti.

- **Il microfono è bloccato**: consenti l’accesso al microfono per questo sito nelle impostazioni del browser. Nell’app per telefono, trovi l’opzione tra le autorizzazioni dell’app.
- **Il microfono è disattivato per The Machine**: nell’app desktop, attivalo nelle impostazioni del computer. Su Mac: Impostazioni di Sistema, Privacy e Sicurezza, Microfono.
- **Nessun microfono trovato**: collegane uno e riprova.
- **Impossibile avviare il microfono**: potrebbe essere in uso da un’altra app. Chiudi quell’app e riprova.
- **Impossibile raggiungere la tua Machine**: la registrazione viene conservata e trascritta quando la tua Machine torna disponibile. Per riprovare prima, tocca **Prova ora**.
- **Non ho sentito nulla**: avvicinati al microfono o parla un po’ più a lungo.
