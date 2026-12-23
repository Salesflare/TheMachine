---
title: Modello
area: settings
summary: Quale modello di IA ti risponde, quanto ragiona e quanto ha consumato dei limiti del tuo piano.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 5c77c64bb09123d6
---
In **Impostazioni**, **Modello** mostra quali modelli di IA svolgono le tue attività e come hai effettuato l’accesso, per esempio con ChatGPT. La riga di ogni modello indica a cosa serve: **Lettura e attività**, **Bozze** oppure **Lettura, attività e bozze** se un solo modello fa tutto.

Le IA con cui chatti, come Claude o ChatGPT collegati alla tua Machine, sono separate: aggiungerle, cambiarle o rimuoverle non modifica nulla qui. Consulta [Cambia o aggiungi un’IA](ai-connections.md#switch-or-add-an-ai).

## IA inclusa o il tuo modello

Se il tuo account ospitato lo consente, **IA** ti permette di scegliere **Inclusa** o **Il tuo modello** e di cambiare scelta quando vuoi. L’IA inclusa non richiede l’accesso e usa modelli più piccoli, adatti all’uso quotidiano: le bozze usano GPT-6.1 Terra, tutto il resto GPT-6 Luna. Il tuo modello usa i modelli più potenti del tuo piano. Quando è attiva l’IA inclusa, una barra mostra quanto hai consumato questo mese e quando si azzera.

La barra risulta piena quando il credito rimasto per il mese non basta per la richiesta successiva.

Con l’IA inclusa, vengono preparate in anticipo meno attività, così da non esaurire mai il credito mensile.

**Il tuo modello** usa il tuo accesso a ChatGPT, Claude o un’altra IA. **Collega il tuo modello** apre la sezione La tua IA nel tuo account, dove puoi accedere. Finché non colleghi un tuo modello, l’IA inclusa continua a funzionare. Quando esaurisci il credito mensile incluso, compare anche **Collega il tuo modello**. Se passi all’IA inclusa dopo aver raggiunto il limite del tuo piano, il lavoro può riprendere subito: i limiti del tuo piano non si applicano all’IA inclusa.

Il tuo modello diventa attivo solo dopo aver risposto a un messaggio di prova. Se non risponde, l’IA inclusa continua a funzionare e **IA** spiega il motivo, per esempio: «La tua IA non ha risposto in tempo.» oppure «La tua IA ha raggiunto il limite di utilizzo.» **Riprova** prova a usare di nuovo il tuo modello.

Se una Machine ospitata non ha un’IA funzionante, per esempio dopo un accesso a ChatGPT o Claude non completato, in cima ad **Attività** compare un avviso: **Accedi di nuovo** apre La tua IA, mentre **Usa l’IA inclusa** avvia subito il lavoro con un solo tocco.

Su una Machine ospitata con accesso a ChatGPT, il modello principale è GPT-6.2 Sol: risponde più velocemente di GPT-6.1 Sol allo stesso prezzo.

Se il tuo accesso a ChatGPT scade, compare **Serve il tuo intervento**. Durante l’orario di lavoro, la tua Machine ti avvisa anche una volta tramite notifica sul telefono, Telegram ed email, in base alle tue impostazioni. Se dopo tre giorni non hai ancora effettuato l’accesso, ricevi un’altra email con il numero di messaggi in attesa. **Accedi di nuovo** riattiva il lavoro in background. Lo stesso avviso vale per l’accesso agli altri modelli.

Se The Machine rinnova automaticamente il tuo accesso a ChatGPT, la riga indica **Accesso mantenuto da The Machine**. Il rinnovo avviene in anticipo, in un momento tranquillo, mai mentre è in corso un’attività. Se la riga indica che il rinnovo non è attivo o continua a non riuscire, il tuo accesso funziona comunque e il team ne viene informato.

Su una Machine ospitata, l’accesso a Claude dura circa un anno. Con `claude auth login`, scade circa quattro settimane dopo l’accesso. Tre giorni prima, compare **Serve il tuo intervento** e ricevi un’email. Alla scadenza, ricevi una notifica e, se non è già stata inviata, anche quell’email. Fino a quando non accedi di nuovo, il lavoro in background resta in attesa. **Accedi di nuovo** risolve il problema con un solo passaggio e il lavoro riprende subito.

Un piano personale ChatGPT o Claude potrebbe usare per impostazione predefinita le tue chat per l’addestramento: **Disattiva l’addestramento con i tuoi dati** apre l’impostazione sul sito del provider, mentre **Fatto** nasconde la riga.

## Vai direttamente a ChatGPT

Sul tuo computer, la tua Machine può mostrare **Continua con ChatGPT** in **Impostazioni**, **Modello** (per ora è disattivato, `chatgpt_own_sign_in` in config.json). Le richieste vengono inviate direttamente a ChatGPT, così le risposte arrivano prima: risposte, domande in Cerca e Aiuto, modifiche a una bozza. Come sempre, l’utilizzo viene conteggiato nel tuo piano ChatGPT.

La tua domanda e i messaggi necessari per rispondere vengono inviati a OpenAI. Le domande poste da una persona della tua Fleet di famiglia non usano mai questo accesso.

L’accesso avviene sulla pagina di ChatGPT, in un browser sul computer su cui gira la tua Machine. Il pulsante compare solo lì, non sul telefono o su un altro computer, e la tua Machine conserva l’accesso solo su quel computer. Dopo aver effettuato l’accesso, vedrai il pulsante e potrai uscire da qualsiasi dispositivo.

Per un piano ChatGPT Business serve prima modificare un’impostazione: un amministratore globale deve aprire [questa pagina](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) e impostare **Usa il piano ChatGPT** su **Consentito**. Fino ad allora, ChatGPT indica che l’organizzazione limita l’accesso. Non sei l’amministratore? **Copia una nota per il tuo amministratore** contiene il testo da inviare. Poi premi di nuovo **Continua con ChatGPT**.

Una volta effettuato l’accesso, **Anche per il lavoro che svolge da sola** è una seconda opzione, disattivata finché non la attivi: si applica a revisioni, briefing e bozze che la tua Machine prepara. Anche i messaggi necessari vengono inviati a OpenAI.

**Gestisci l’utilizzo** apre le impostazioni di ChatGPT, dove puoi vedere quanto hanno usato le tue app e impostare un limite per ciascuna. Quando compare **Limite di utilizzo raggiunto**, le risposte restano in attesa finché ChatGPT non può riprendere.

**Esci** termina la sessione su ChatGPT e sul tuo computer. Gli altri accessi a ChatGPT restano invariati.

## Modello e ragionamento per le chat

In **Chat**, scegli il modello e il livello di ragionamento per le chat delle tue attività e per Aiuto. Vedrai solo i modelli e i livelli disponibili per il tuo accesso.

Quando esce una nuova versione di un modello già presente nell’elenco, la tua Machine può aggiungerla al selettore. Lo controlla ogni giorno e dopo un aggiornamento o un accesso. Il modello selezionato resta invariato e quelli che rimuovi non vengono aggiunti di nuovo. L’IA inclusa continua a usare i propri modelli.

Più ragionamento aiuta a rispondere meglio alle domande difficili, ma è più lento e consuma più credito del tuo piano. **Ragionamento ultra** coinvolge assistenti per le domande più difficili e consuma più credito. Una nuova Machine usa inizialmente **Ragionamento basso**: buoni risultati consumando molto meno credito del tuo piano. Le modifiche si applicano dal messaggio successivo.

Per cambiare l’impostazione solo per una chat, tocca il modello o il livello di ragionamento sotto la casella del messaggio. Seleziona di nuovo l’opzione Impostazioni per seguire le impostazioni generali.

I controlli, il tuo profilo e le bozze preparate in anticipo continuano a usare il proprio modello.

## Limiti

Se il tuo piano prevede limiti di utilizzo, come i limiti di 5 ore e settimanali dei piani ChatGPT o Claude, vedrai quanto ne hai consumato e quando si azzera ciascun limite. Consultare i dati non consuma il tuo piano.

## Spazio per le tue chat

Il lavoro in background lascia spazio alle tue chat. Si mette in pausa quando raggiunge circa il 65% del limite di 5 ore. Il controllo dei nuovi messaggi continua fino a circa il 90% del limite settimanale; le altre attività consumano circa un settimo del limite settimanale al giorno. Un accesso senza limiti, come una chiave API, non viene mai messo in pausa.

Se GPT Astra è il tuo modello principale, il lavoro in background usa il modello Sol idoneo più recente del tuo elenco, dello stesso provider. Se l’elenco non contiene modelli Sol, la tua Machine ne aggiunge uno quando ne trova uno idoneo. Fino ad allora, o se rimuovi l’unico Sol, il lavoro in background continua a usare il modello principale. Astra non viene usato come alternativa per il lavoro in background. Le tue chat continuano a usare il modello che hai scelto.

Con un accesso a ChatGPT e una versione di OpenClaw precedente a 2026.11.10, quando è consentito il lavoro in background usa GPT-6.1 Sol al posto di GPT-6.2 Sol. In quella versione, GPT-6.2 Sol non riutilizza le istruzioni memorizzate nella cache e quindi consuma più credito del tuo piano.

Prima di un controllo, un modello più piccolo (GPT-6 Luna con ChatGPT, Haiku con Claude) mette da parte newsletter, promozioni e avvisi delle app che chiaramente non richiedono attenzione, così i controlli consumano meno credito del tuo piano. Restano comunque ricercabili. I messaggi scritti da una persona, le fatture, gli avvisi di sicurezza e i codici di accesso vengono sempre controllati.

## Prima di raggiungere un limite

Se al tuo piano ChatGPT restano degli azzeramenti, in Attività compare brevemente un messaggio quando il lavoro in background rallenta: intorno al 65% del limite di 5 ore o al 90% del limite settimanale. Indica quanto hai consumato e quanti azzeramenti restano. **Usa un azzeramento** azzera i limiti dopo la tua conferma. × nasconde il messaggio fino al successivo azzeramento del limite. Se non hai azzeramenti disponibili, non compare nulla.

Su una Machine ospitata, la tua Machine può vedere e usare gli azzeramenti quando Codex sulla tua Machine ha effettuato l’accesso allo stesso account ChatGPT. Fino ad allora, in Attività e in Impostazioni compare **Attiva i ripristini**. Apre la sezione Codex della pagina di configurazione, dove accedi con un codice, come per il tuo accesso a ChatGPT.

## Quando raggiungi un limite

In cima alla dashboard compare il limite raggiunto e l’ora in cui si azzera. Il lavoro resta in attesa, poi riprende da dove si era interrotto. Non perdi nulla. Se il tuo piano ChatGPT include degli azzeramenti, **Usa un azzeramento** azzera i limiti. Su una Machine ospitata senza accesso a Codex, **Attiva i ripristini** apre invece la pagina di configurazione. Negli altri casi, **Vedi gli azzeramenti in ChatGPT** apre la pagina di ChatGPT.

Se raggiungi il limite prima di dare una prima occhiata, Attività te lo segnala e la prima occhiata si avvia automaticamente quando il limite si azzera. Se l’account associato a una chiave API ha esaurito i crediti, ricaricali presso il provider: la prima occhiata si avvia automaticamente entro pochi minuti. Una chiave API senza limiti di utilizzo consultabili, come una chiave Gemini gratuita, viene considerata limitata se il provider continua a rifiutarla: in quel caso il lavoro resta in attesa per mezz’ora tra un tentativo e l’altro.

I limiti delle chiavi gratuite sono troppo bassi per la tua Machine e aspettare non risolve il problema. Se una chiave gratuita, o una chiave Gemini che non supera un breve test, raggiunge il limite, **Serve il tuo intervento** indica: «La tua chiave IA continua a raggiungere i limiti, come succede con le chiavi gratuite.» Usa una chiave con la fatturazione attiva. Su una Machine ospitata, **Scegli la tua IA** apre La tua IA e **Usa l’IA inclusa** permette di passare subito con un solo tocco.

Se la tua IA non risponde in tempo al breve test o OpenClaw è ancora in avvio, Attività mostra: «La tua IA non ha ancora risposto. Riproverà tra qualche minuto.» Non devi fare nulla: il test si ripete automaticamente.

Se il provider IA rifiuta la tua chiave API o la relativa fatturazione prima della prima occhiata, per esempio perché la chiave è stata eliminata, la prima occhiata resta in attesa. **Serve il tuo intervento** indica: «La tua chiave API ha smesso di funzionare. Controlla i crediti, aggiungi una nuova chiave o usa un’altra IA.»

Su una Machine ospitata, **Scegli la tua IA** apre La tua IA, dove puoi incollare una nuova chiave, mentre **Usa l’IA inclusa** permette di passare subito con un solo tocco. Quando la nuova chiave risponde a un breve test, la prima occhiata si avvia automaticamente.

Per gli altri limiti, una Machine ospitata che offre l’IA inclusa ti chiede cosa fare quando raggiungi il limite: «Hai raggiunto il limite di ChatGPT. Vuoi continuare con l’IA inclusa fino al ripristino?» **Usa l’IA inclusa** permette al lavoro di riprendere subito. Lo stesso messaggio compare nella sezione IA della pagina di configurazione.

Il tuo modello resta il modello principale: l’IA inclusa lo sostituisce solo finché dura il limite e la dashboard indica: «Uso l’IA inclusa fino al ripristino del limite di ChatGPT alle 18:30.» Dopo il ripristino, il tuo modello torna attivo automaticamente. Quando esaurisci il credito mensile incluso, il lavoro resta in attesa come prima.

Se l’IA inclusa è il modello principale e hai esaurito il credito mensile, il lavoro resta in attesa fino al mese successivo e in cima alla dashboard compare un messaggio, per esempio: «Limite di utilizzo dell’IA inclusa raggiunto. Si azzera il 1° gen.» Per continuare prima di allora, passa al tuo modello in **Impostazioni**, **Modello**.

## Con un modello alternativo

Se la tua Machine ha un modello alternativo associato a un altro piano o provider, subentra quando raggiungi un limite e il lavoro non resta in attesa. In cima alla dashboard compare: «Limite di ChatGPT raggiunto, uso il modello alternativo.» Se il modello alternativo smette di funzionare, il lavoro torna in pausa.

Se il servizio IA di un’attività è sovraccarico o smette brevemente di rispondere, l’attività continua con un modello alternativo funzionante che hai configurato, anche se ha già iniziato a usare gli strumenti. Senza un modello alternativo funzionante, resta in attesa e riprova per un massimo di sei ore. Le nuove attività continuano a usare il modello abituale.

## Cambiare il modello principale

Il modello principale è quello usato dal resto di The Machine. Su una Machine ospitata, puoi cambiarlo nella pagina di configurazione, in La tua IA, oppure con **Cambia metodo di accesso** in **IA**. Sul tuo computer, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) e la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
