---
title: ChatGPT
area: connections
summary: Accedi con ChatGPT per usare la tua Machine con il tuo piano ChatGPT e importare le tue skill di ChatGPT.
covers: chatgpt
code: dashboard/shell-ai-signin.js, docs/models.md, docs/skills.md, machine/skills/core.py
site: Sign in with ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: f2f2781293fd906b
---
## A cosa serve

Accedi con ChatGPT e la tua Machine lo userà per leggere e redigere testi, con il tuo piano ChatGPT. Non addestriamo modelli di IA: le richieste vanno direttamente a OpenAI, con il tuo account e secondo i termini di OpenAI.

## Accedi

Su una Machine ospitata, premi **Accedi con ChatGPT** nella pagina di configurazione.

Se esci in un secondo momento, premi **Accedi di nuovo** in cima ad Attività o nel messaggio email o Telegram che ne parla. Si fa tutto in un’unica finestra: premi **Copia il codice e apri OpenAI**, incolla il codice e torna qui. La tua Machine farà una breve domanda a ChatGPT e ti dirà se funziona. Se il codice scade, premi **Richiedi un nuovo codice**. L’accesso precedente resta attivo finché non approvi quello nuovo.

Vedi una scheda in cima ad Attività che ti chiede di premere **Accedi con ChatGPT**? Questa modalità non richiede un codice. Nell’app di The Machine, autorizza l’accesso nella pagina di ChatGPT e torna qui. Nel browser, la pagina termina su un’altra pagina che non si apre: copia l’indirizzo, torna qui e premi **Incolla l’indirizzo**. Serve un piano a pagamento.

Se hai scelto l’IA inclusa, continuerà a occuparsi del lavoro. Premi **Usa il tuo ChatGPT** per passare a ChatGPT.

La prima volta:

**Passaggio 1.** Apri [le impostazioni di sicurezza di ChatGPT](https://chatgpt.com/settings/security). In fondo, attiva «Abilita l’accesso con codice dispositivo per Codex, Excel, PowerPoint e Word». Se è già attivo, vai al passaggio 2. Non trovi questa opzione? Hai un piano aziendale: vedi sotto.

**Passaggio 2.** Premi **Copia il codice e apri OpenAI**, poi incolla il codice. Se in seguito OpenAI rifiuta il codice, trovi gli stessi interruttori in **OpenAI rifiuta il codice?**. Preferisci non usare ChatGPT? Premi **Usa un’altra opzione**.

Se dopo circa un minuto è ancora in attesa, controlla di nuovo l’interruttore nelle [impostazioni di sicurezza di ChatGPT](https://chatgpt.com/settings/security). Se il codice scade, premi **Nuovo codice**.

Se la pagina mostra **Usa l’IA inclusa**, premilo per iniziare senza accedere. L’IA inclusa usa Microsoft Azure OpenAI. Le richieste possono essere elaborate anche al di fuori dell’UE. Il codice resta disponibile in **Collega anche ChatGPT**: approvalo e ChatGPT prenderà il posto dell’IA inclusa. Se il codice scade, l’IA inclusa continuerà a funzionare e potrai richiedere un nuovo codice.

Sul tuo computer, premi **Continua con ChatGPT** in **Impostazioni**, **Modello**. Se la tua Machine usa OpenClaw, esegui `openclaw models auth login` in un terminale.

## Piani aziendali

Con ChatGPT Business, Enterprise o Edu, è l’area di lavoro a decidere se i membri possono accedere con un codice. Finché non lo consente, la pagina di OpenAI ti chiederà di contattare l’amministratore dell’area di lavoro e il codice nella pagina di configurazione scadrà.

Il proprietario o l’amministratore dell’area di lavoro può attivare questa opzione in ChatGPT:

1. Apri [Impostazioni dell’area di lavoro, Autorizzazioni e ruoli](https://chatgpt.com/admin/permissions).
2. Cerca «Codex Locale» (in alcune aree di lavoro «Codex e Work Locale»).
3. Attiva «Consenti ai membri di usare Codex in locale» (o «Consenti ai membri di usare Codex e Work in locale») e «Abilita l’autenticazione con codice dispositivo per Codex CLI».

Poi inserisci il codice oppure, se è scaduto, premi **Nuovo codice**. Non sei amministratore? Invia queste istruzioni a chi lo è. Nel frattempo, se la pagina di configurazione offre l’opzione, **Usa l’IA inclusa** per iniziare senza accedere.

## Limiti di utilizzo

Un piano ChatGPT ha un limite di 5 ore e un limite settimanale. In **Impostazioni**, **Modello** puoi vedere quanto hai usato di ciascun limite e quando si azzera. Le attività in background si interrompono ben prima di raggiungere un limite, così resta spazio per le tue chat. Quando raggiungi un limite, in cima alla dashboard trovi l’ora in cui si azzera. Vedi [Modello](model.md).

## Importa le tue skill di ChatGPT

In **Apprendimento**, **Skill**, premi **Importa**, scegli **Da ChatGPT** e premi **Trova le mie skill**. Verranno importate solo le relative istruzioni. Vedi [Skill](skills.md).

## Rimuovi ChatGPT

Scegli un altro modello nella pagina di configurazione oppure, sul tuo computer, accedi a un altro provider nello stesso modo. Per revocare l’accesso da OpenAI, esci dalla sessione nelle impostazioni di sicurezza di ChatGPT.
