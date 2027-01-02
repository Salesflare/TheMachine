---
title: Input vocale
area: cards
summary: Parla invece di digitare. Le tue parole compariranno nella casella del messaggio, così potrai controllarle. Non verrà inviato nulla.
covers: voice-input
code: machine/voice/voice_input.py, machine/voice/voice_worker.py, dashboard.html
order: 7
keywords: voice, dictate, dictation, speak, talk, microphone, mic, speech, transcribe
translated: 833b6191a6ca804a
---
## Parla invece di digitare

Tocca il microfono in una casella di messaggio: nella chat di un’attività, in **Nuova attività**, in **Aiuto** o nella casella in cui modifichi una bozza. Parla, poi tocca il segno di spunta. Oppure tieni premuto il microfono mentre parli e rilascialo quando hai finito.

Mentre ascolta, la casella mostra un timer e il testo riconosciuto fino a quel momento. Tocca la X per interrompere senza salvare nulla. La registrazione si interrompe automaticamente dopo 2 minuti.

Il testo compare nella casella, nel punto in cui si trovava il cursore. Non viene inviato nulla: leggilo, modificalo come preferisci e invialo tu.

## Dove viene elaborata la tua voce

Scegli l’opzione in **Impostazioni**, **Generale**, sotto **Input vocale**. Una breve indicazione mostra quale opzione è attiva.

- **Automatico** (impostazione predefinita): OpenAI trascrive la registrazione quando la tua Machine usa OpenAI (con una chiave OpenAI o un piano ChatGPT che supporta l’audio). Altrimenti se ne occupa la tua Machine e la registrazione non la lascia.
- **Con Microsoft Azure**: su una Machine ospitata senza OpenAI, oppure con la tua chiave Azure per Parla dal vivo, **Automatico** potrebbe chiederti una volta se quello che dici può essere inviato a Microsoft Azure per essere convertito in testo. Non conserviamo l’audio. Anche i messaggi vocali inviati al tuo bot Telegram e le note vocali di WhatsApp seguono lo stesso percorso, fino a 300 minuti al mese. Superato questo limite, se ne occupa la tua Machine fino al giorno 1. Con la tua chiave non c’è questo limite. Scegli **Tieni tutto su questa Machine** e l’audio non viene inviato a Microsoft Azure. [Ascolta tutto il giorno](wear-os.md#listen-all-day) non lo invia mai.
- **Su questa Machine**: la tua Machine li elabora sempre, anche se OpenAI è configurato. Vale anche per i messaggi vocali inviati [al bot in Telegram](telegram.md).
- **Con OpenAI**: la registrazione viene sempre elaborata da OpenAI.

Senza OpenClaw, viene usato prima un modello di riconoscimento vocale che hai indicato per il tuo indirizzo IA, una volta che ha trascritto una breve registrazione di prova. In questo caso, un piano ChatGPT da solo non basta, quindi se ne occupa la tua Machine.

La registrazione viene eliminata non appena il testo è pronto.

## Preparazione

Per convertire direttamente il parlato in testo, la tua Machine scarica prima in background un modello vocale (da 40 a 500 MB), quando è inattiva. Nel frattempo, in Impostazioni compare **Preparazione (in background)**. Il download viene saltato se usi OpenAI.

Fino ad allora, **Automatico** usa il riconoscimento vocale del browser, se disponibile, e lo segnala sotto la casella. Alcuni browser inviano la registrazione al produttore. Se hai selezionato **Su questa Machine**, la registrazione resta in attesa e nella casella compare «Preparazione dell’input vocale…» con il tempo rimanente.

## Impostazioni

- **Trascritto**: **Automatico**, **Su questa Machine** o **Con OpenAI**.
- **Precisione** (sulla tua Machine, se ha più di un modello): **Più preciso** funziona meglio per la maggior parte delle lingue. **Più veloce** è più rapido ma commette più errori, ed è l’impostazione predefinita su una Machine Standard.
- **Lingua**: **Rileva** funziona con tutte le lingue dell’app. Selezionare la tua lingua è un po’ più veloce.
- **La tua voce** (solo se è attivo l’esperimento con le etichette vocali per [Ascolta tutto il giorno](wear-os.md#listen-all-day)): mostra cosa ha imparato la tua Machine dalle tue registrazioni, così i suoi appunti possono indicare cosa hai detto. **Elimina** la fa dimenticare.

Per parlare ad alta voce con The Machine, vedi [Parla dal vivo](talk-live.md).

## Se non funziona

Se non succede nulla quando tocchi il microfono, prova prima le prime due soluzioni.

- **Il microfono è bloccato**: consenti l’uso del microfono per questo sito nelle impostazioni del browser. Nell’app per il telefono, lo trovi nelle autorizzazioni dell’app.
- **Il microfono è disattivato per The Machine**: nell’app desktop, attivalo nelle impostazioni del computer. Su Mac: Impostazioni di Sistema, Privacy e sicurezza, Microfono.
- **Nessun microfono trovato**: collegane uno e riprova.
- **Impossibile avviare il microfono**: potrebbe essere in uso da un’altra app. Chiudi l’app e riprova.
- **Impossibile raggiungere la tua Machine**: la registrazione viene conservata e trascritta quando la tua Machine torna disponibile. Per riprovare prima, tocca **Prova ora**.
- **Non ho rilevato nulla**: avvicinati al microfono o parla un po’ più a lungo.
