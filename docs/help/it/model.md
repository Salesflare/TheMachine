---
title: Modello
area: settings
summary: Quale modello di IA risponde per te, quanto ragiona e quanta parte dei limiti del tuo piano ha già usato.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 9cff4d9ebc0e5d1a
---
In **Impostazioni**, **Modello** mostra quali modelli di IA svolgono le tue attività e con quale account hai effettuato l’accesso, per esempio ChatGPT. La riga di ogni modello indica a cosa serve: **Lettura e attività**, **Bozze** oppure **Lettura, attività e bozze** se un solo modello si occupa di tutto.

Le IA con cui chatti, come Claude o ChatGPT collegati alla tua Machine, sono separate: aggiungerne una, passare a un’altra o rimuoverla non cambia nulla qui. Consulta [Passare a un’altra IA o aggiungerne una](ai-connections.md#switch-or-add-an-ai).

## IA inclusa o il tuo modello

Se il tuo account ospitato lo consente, **IA** ti permette di scegliere **Inclusa** o **Il tuo modello** e di cambiare scelta in qualsiasi momento. L’IA inclusa non richiede l’accesso e usa modelli più piccoli, adatti all’uso quotidiano: per le bozze usa GPT-6.1 Terra, per tutto il resto GPT-6 Luna. Il tuo modello usa quelli più potenti del tuo piano. Quando è attiva l’IA inclusa, una barra indica quanto hai consumato questo mese e quando si azzera.

La barra risulta piena quando il credito rimasto per il mese non basta per la prossima richiesta.

Con l’IA inclusa vengono preparate in anticipo meno attività, con un ritmo che evita di esaurire il credito mensile.

**Il tuo modello** usa il tuo account ChatGPT, Claude o un altro account IA. **Collega il tuo modello** apre la sezione La tua IA del tuo account, dove puoi effettuare l’accesso. Finché non colleghi un modello, l’IA inclusa continua a funzionare. Quando esaurisci il credito mensile incluso, compare anche **Collega il tuo modello**. Se passi all’IA inclusa dopo aver raggiunto il limite del tuo piano, il lavoro può riprendere subito: i limiti del tuo piano non si applicano all’IA inclusa.

Il tuo modello entra in funzione solo dopo aver risposto a un messaggio di prova. Se non risponde, l’IA inclusa continua a funzionare e **IA** spiega il motivo, per esempio «La tua IA non ha risposto in tempo» o «Hai raggiunto il limite di utilizzo della tua IA». **Riprova** invia un’altra richiesta al tuo modello.

Se una Machine ospitata non ha un’IA funzionante, per esempio perché l’accesso a ChatGPT o Claude non è stato completato, lo segnala in cima ad **Attività**: **Accedi di nuovo** apre la sezione La tua IA, mentre **Usa l’IA inclusa** fa ripartire il lavoro con un solo tocco.

Su una Machine ospitata con accesso a ChatGPT, il modello principale è GPT-6.2 Sol: risponde più velocemente di GPT-6.1 Sol allo stesso prezzo.

Se la sessione ChatGPT scade, viene mostrato **Serve il tuo intervento**. Durante l’orario di lavoro, la tua Machine ti avvisa anche una volta con una notifica sul telefono, su Telegram e via email, in base alle tue impostazioni. **Accedi di nuovo** fa ripartire il lavoro in background. Lo stesso avviso vale per gli accessi agli altri modelli.

Quando The Machine rinnova automaticamente il tuo accesso a ChatGPT, la riga mostra **Accesso mantenuto da The Machine**. Il rinnovo avviene in anticipo, in un momento tranquillo e mai mentre è in corso un’attività. Se la riga indica che il rinnovo non è attivo o continua a non riuscire, il tuo accesso funziona comunque e il team ne viene informato.

Su una Machine ospitata, l’accesso a Claude dura circa un anno. Con `claude auth login`, scade circa quattro settimane dopo l’accesso. Tre giorni prima, compare **Serve il tuo intervento** e ricevi un’email. Alla scadenza ricevi una notifica e, se non l’hai già ricevuta, anche quell’email. Il lavoro in background resta in attesa finché non accedi di nuovo. **Accedi di nuovo** risolve il problema in un solo passaggio e il lavoro riparte subito.

Per impostazione predefinita, un piano personale ChatGPT o Claude potrebbe usare le tue chat per l’addestramento: **Disattiva l’addestramento con i tuoi dati** apre l’impostazione sul sito del provider e **Fatto** nasconde la riga.

## Modello e ragionamento per le chat

In **Chat**, scegli il modello e il livello di ragionamento per le chat delle tue attività e per l’assistenza. Vedrai solo i modelli e i livelli disponibili con il tuo accesso.

Quando esce una versione più recente di un modello già presente nell’elenco, la tua Machine può aggiungerla al selettore. Controlla ogni giorno e dopo un aggiornamento o un nuovo accesso. Il modello selezionato resta invariato e quelli che rimuovi non vengono aggiunti di nuovo. L’IA inclusa usa i propri modelli.

Un livello di ragionamento più alto migliora le risposte alle domande difficili, ma è più lento e consuma di più il tuo piano. **Ragionamento ultra** coinvolge assistenti per le domande più complesse e consuma più di tutti. Una nuova Machine parte da **Ragionamento basso**: offre buoni risultati consumando molto meno del tuo piano. Le modifiche si applicano dal messaggio successivo.

Per cambiarlo solo in una chat, tocca il modello o il livello di ragionamento sotto il campo del messaggio. Scegli di nuovo l’opzione di **Impostazioni** per seguire le impostazioni.

I controlli, il tuo profilo e le bozze preparate in anticipo continuano a usare il proprio modello.

## Limiti

Se il tuo piano ha limiti di utilizzo, come quelli di 5 ore e settimanali dei piani ChatGPT o Claude, vedrai quanto ne hai consumato e quando si azzera ciascun limite. Consultare non consuma il tuo piano.

## Spazio per le tue chat

Il lavoro in background lascia spazio alle tue chat. Si mette in pausa quando raggiungi circa il 65% del limite di 5 ore. I controlli dei nuovi messaggi continuano fino a circa il 90% del limite settimanale; le altre attività consumano circa un settimo del limite settimanale al giorno. Un accesso senza limiti, come una chiave API, non viene mai messo in pausa.

Se GPT Astra è il tuo modello principale, il lavoro in background usa il modello Sol idoneo più recente nell’elenco dello stesso provider. Se nell’elenco non c’è un Sol, la tua Machine ne aggiunge uno quando ne trova uno idoneo. Fino a quel momento, o se rimuovi l’unico Sol, il lavoro in background continua a usare il modello principale. Astra non viene usato come alternativa per il lavoro in background. Le tue chat continuano a usare il modello che hai scelto.

Con un accesso a ChatGPT e una versione di OpenClaw precedente a 2026.11.10, il lavoro in background usa GPT-6.1 Sol al posto di GPT-6.2 Sol, quando disponibile. In quella versione, GPT-6.2 Sol non riutilizza le istruzioni salvate nella cache e consuma quindi di più il tuo piano.

Prima di un controllo, un modello leggero (GPT-6 Luna con ChatGPT, Haiku con Claude) mette da parte newsletter, promozioni e notifiche delle app che chiaramente non richiedono attenzione, così i controlli consumano meno del tuo piano. Questi messaggi restano consultabili con la ricerca. I messaggi scritti da una persona, le bollette, gli avvisi di sicurezza e i codici di accesso vengono sempre controllati.

## Prima di raggiungere un limite

Se il tuo piano ChatGPT ha azzeramenti disponibili, in Attività compare un breve avviso quando il lavoro in background rallenta: intorno al 65% del limite di 5 ore o al 90% del limite settimanale. L’avviso indica quanto hai consumato e quanti azzeramenti restano. **Usa un azzeramento** riavvia i limiti dopo la tua conferma. × nasconde l’avviso fino al successivo azzeramento del limite. Se non hai azzeramenti disponibili, non compare alcun avviso.

Su una Machine ospitata, la tua Machine può vedere e usare gli azzeramenti quando accedi a Codex sulla tua Machine con lo stesso account ChatGPT. Fino ad allora, in Attività e in Impostazioni compare **Attiva i ripristini**. Apre la sezione Codex della pagina di configurazione, dove accedi con un codice, come per l’accesso a ChatGPT.

## Quando raggiungi un limite

In cima alla dashboard viene indicato quale limite hai raggiunto e quando si azzera. Il lavoro resta in attesa, poi riprende da dove si era interrotto. Non perdi nulla. Se il tuo piano ChatGPT ha azzeramenti disponibili, **Usa un azzeramento** riavvia i limiti. Su una Machine ospitata senza accesso a Codex, **Attiva i ripristini** apre invece la pagina di configurazione. Altrimenti, **Vedi gli azzeramenti in ChatGPT** apre la pagina di ChatGPT.

Se raggiungi il limite prima del primo controllo, Attività te lo segnala e il primo controllo si avvia automaticamente quando il limite si azzera. Se l’account associato a una chiave API ha esaurito i crediti, aggiungine altri tramite il provider: il primo controllo si avvierà automaticamente entro pochi minuti. Una chiave API senza limiti di utilizzo consultabili, come una chiave Gemini gratuita, viene considerata limitata se il provider continua a rifiutarla: in questo caso, il lavoro resta in attesa per mezz’ora tra un tentativo e l’altro.

I limiti delle chiavi gratuite sono troppo bassi per la tua Machine e aspettare non risolve il problema. Quando una chiave gratuita, o una chiave Gemini che non riesce a completare un breve test, raggiunge il limite, **Serve il tuo intervento** mostra «La tua chiave IA continua a raggiungere i limiti, come succede con le chiavi gratuite». Usa una chiave con la fatturazione attiva. Su una Machine ospitata, **Scegli la tua IA** apre la sezione La tua IA e **Usa l’IA inclusa** ti permette di passare subito all’IA inclusa con un solo tocco.

Se la tua IA non risponde in tempo al breve test o OpenClaw è ancora in fase di avvio, in Attività compare «La tua IA non ha ancora risposto. Riproverà tra qualche minuto». Non devi fare nulla: il test viene ripetuto automaticamente.

Se il provider della tua IA rifiuta la chiave API o il relativo pagamento prima del primo controllo, per esempio perché la chiave è stata eliminata, il primo controllo resta in attesa. **Serve il tuo intervento** mostra «La tua chiave API ha smesso di funzionare. Controlla i crediti, aggiungi una nuova chiave o usa un’altra IA».

Su una Machine ospitata, **Scegli la tua IA** apre la sezione La tua IA, dove puoi incollare una nuova chiave, mentre **Usa l’IA inclusa** ti permette di passare subito all’IA inclusa con un solo tocco. Quando la nuova chiave risponde a un breve test, il primo controllo si avvia automaticamente.

Per gli altri limiti, quando un account ospitato che offre l’IA inclusa raggiunge un limite, compare una richiesta: «Hai raggiunto il limite di ChatGPT. Vuoi continuare con l’IA inclusa fino all’azzeramento?». **Usa l’IA inclusa** ti permette di continuare subito. Lo stesso avviso compare nella sezione IA della pagina di configurazione.

Il tuo modello resta quello principale: l’IA inclusa lo sostituisce solo finché dura il limite e la dashboard mostra «Uso l’IA inclusa fino all’azzeramento del limite ChatGPT alle 18:30». Quando il limite si azzera, il tuo modello riprende automaticamente a funzionare. Se hai esaurito il credito mensile incluso, il lavoro resta in attesa come prima.

Quando l’IA inclusa è il modello principale e il credito mensile è esaurito, il lavoro resta in attesa fino al mese successivo e la dashboard lo segnala in cima, per esempio con «Limite di utilizzo dell’IA inclusa raggiunto. Si azzera il 1 gen». Per continuare prima, passa al tuo modello in **Impostazioni**, **Modello**.

## Con un modello alternativo

Se la tua Machine ha un modello alternativo associato a un altro piano o provider, subentra quando raggiungi un limite e il lavoro non resta in attesa. In cima alla dashboard compare «Limite ChatGPT raggiunto, in uso il modello alternativo». Se anche il modello alternativo smette di funzionare, tornano le pause.

Se il servizio IA di un’attività è sovraccarico o smette brevemente di rispondere, l’attività prosegue con un modello alternativo funzionante che hai configurato, anche se ha già iniziato a usare strumenti. Se non c’è un modello alternativo funzionante, resta in attesa e riprova per un massimo di sei ore. Le nuove attività continuano ad avviarsi con il modello che usi di solito.

## Cambiare il modello principale

Il modello principale è quello che usa il resto di The Machine. Su una Machine ospitata, puoi cambiarlo nella pagina di configurazione, nella sezione La tua IA, oppure con **Cambia metodo di accesso** sotto **IA**. Sul tuo computer, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) e la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
