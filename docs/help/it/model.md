---
title: Modello
area: settings
summary: Quale modello IA risponde per te, quanto ragiona e quanto ha usato dei limiti del tuo piano.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 348eef000b7ea857
---
**Impostazioni**, **Modello** mostra quali modelli IA svolgono il tuo lavoro e come hai effettuato l’accesso, per esempio con ChatGPT. La riga di ogni modello indica a cosa serve: **Lettura e attività**, **Bozze** oppure **Lettura, attività e bozze** se un solo modello fa tutto.

Le IA con cui chatti, come Claude o ChatGPT collegata alla tua Machine, sono separate: aggiungerne una, cambiarla o rimuoverla non modifica nulla qui. Vedi [Cambia o aggiungi un’IA](ai-connections.md#switch-or-add-an-ai).

## IA inclusa o il tuo modello

Se il tuo account ospitato lo consente, **IA** ti permette di scegliere **Inclusa** oppure **Il tuo modello** e di cambiare idea in qualsiasi momento. L’IA inclusa non richiede l’accesso e usa modelli più piccoli, adatti all’uso quotidiano: le bozze usano GPT-6.1 Terra, tutto il resto GPT-6 Luna. Il tuo modello usa i modelli più potenti del tuo piano. Mentre usi l’IA inclusa, una barra mostra quanto del tuo utilizzo mensile è stato consumato e quando si azzera.

La barra risulta piena quando ciò che resta del mese non basta per la richiesta successiva.

Con l’IA inclusa vengono preparate in anticipo meno attività, così non si esaurisce mai il tuo utilizzo mensile.

**Il tuo modello** usa l’accesso a ChatGPT, Claude o un’altra IA. **Collega il tuo modello** apre la sezione La tua IA del tuo account, dove puoi effettuare l’accesso. Finché non colleghi un tuo modello, l’IA inclusa continua a funzionare. Quando esaurisci l’utilizzo incluso del mese, lì compare anche **Collega il tuo modello**. Se passi all’IA inclusa dopo aver raggiunto il limite del tuo piano, il lavoro può riprendere subito: i limiti del tuo piano non si applicano all’IA inclusa.

Il tuo modello entra in funzione solo dopo aver risposto a un messaggio di prova. Se non risponde, l’IA inclusa continua a funzionare e **IA** spiega il motivo, per esempio «La tua IA non ha risposto in tempo» o «Hai raggiunto il limite di utilizzo della tua IA». **Riprova** prova di nuovo a usare il tuo modello.

Se una Machine ospitata non ha un’IA funzionante, per esempio perché l’accesso a ChatGPT o Claude non è stato completato, in cima ad **Attività** compare un avviso: **Accedi di nuovo** apre La tua IA e **Usa l’IA inclusa** fa ripartire il lavoro con un solo tocco.

Su una Machine ospitata con accesso a ChatGPT, il modello principale è GPT-6.2 Sol: risponde più velocemente di GPT-6.1 Sol allo stesso prezzo.

Se la sessione di ChatGPT termina, **Serve il tuo intervento** ti avvisa. Durante l’orario di lavoro, la tua Machine ti avvisa anche una volta con una notifica sul telefono, su Telegram e via email, in base alle tue impostazioni. Se dopo tre giorni non hai ancora effettuato l’accesso, ricevi un’altra email con il numero di messaggi in attesa. **Accedi di nuovo** fa ripartire il lavoro in background. Lo stesso avviso si applica agli accessi ad altri modelli.

Quando The Machine rinnova automaticamente il tuo accesso a ChatGPT, la riga mostra **Accesso mantenuto da The Machine**. Il rinnovo avviene in anticipo, in un momento tranquillo, mai mentre è in corso un’attività. Se la riga indica che il rinnovo non è attivo o continua a non riuscire, il tuo accesso funziona comunque e il team ne viene informato.

Su una Machine ospitata, l’accesso a Claude dura circa un anno. Con `claude auth login`, termina circa quattro settimane dopo aver effettuato l’accesso. Tre giorni prima, **Serve il tuo intervento** ti avvisa e ricevi un’email. Quando l’accesso termina, ricevi una notifica e, se non è già stata inviata, anche quell’email. Il lavoro in background resta in attesa finché non accedi di nuovo. **Accedi di nuovo** risolve il problema in un passaggio e il lavoro riparte subito.

Un piano personale ChatGPT o Claude potrebbe usare le tue chat per l’addestramento per impostazione predefinita: **Disattiva l’addestramento con i tuoi dati** apre questa impostazione presso il provider, mentre **Fatto** nasconde la riga.

## Vai direttamente a ChatGPT

Su un computer di tua proprietà, la tua Machine può mostrare **Continua con ChatGPT** in **Impostazioni**, **Modello** (per ora disattivato, `chatgpt_own_sign_in` in config.json). Le tue richieste vengono inviate direttamente a ChatGPT, così ricevi le risposte prima: risposte, domande in Cerca e Aiuto e modifiche a una bozza. Come sempre, il loro utilizzo viene conteggiato nel tuo piano ChatGPT.

La tua domanda e i messaggi necessari per rispondere vengono inviati a OpenAI. Le domande di una persona della tua Fleet di famiglia non usano mai questo accesso.

Accedi con un browser sul computer su cui è in esecuzione la tua Machine. Lo farai sulla pagina di ChatGPT e la tua Machine manterrà l’accesso solo su quel computer.

Dopo aver effettuato l’accesso, **Anche per il lavoro che svolge da sola** è una seconda opzione, disattivata finché non la attivi. Si applica a revisioni, riepiloghi e bozze che la tua Machine prepara. Anche i messaggi per queste attività vengono inviati a OpenAI.

**Gestisci l’utilizzo** apre le impostazioni di ChatGPT, dove puoi vedere cosa hanno usato le tue app e impostare un limite per ciascuna. Quando compare **Limite di utilizzo raggiunto**, le risposte restano in attesa finché ChatGPT non è di nuovo disponibile.

**Esci** termina la sessione lì e sul tuo computer. La sessione di ChatGPT sugli altri dispositivi non cambia.

## Modello e ragionamento per le chat

In **Chat**, scegli il modello e il livello di ragionamento per le chat delle tue attività e per Aiuto. Vedrai solo i modelli e i livelli disponibili con il tuo accesso.

Quando esce una versione più recente di un modello già presente nell’elenco, la tua Machine può aggiungerla al selettore. Controlla ogni giorno e dopo un aggiornamento o un accesso. Il modello che stai usando resta selezionato e i modelli che rimuovi restano rimossi. L’IA inclusa mantiene i propri modelli.

Un ragionamento più approfondito migliora le risposte alle domande difficili, ma è più lento e usa una quantità maggiore del tuo piano. **Ragionamento ultra** coinvolge assistenti per le domande più difficili e usa la quantità maggiore. Una nuova Machine inizia con **Ragionamento basso**: offre buoni risultati usando molto meno del tuo piano. Le modifiche si applicano dal messaggio successivo.

Per cambiare l’impostazione solo per una chat, tocca il modello o il livello di ragionamento sotto la casella del messaggio. Seleziona di nuovo l’opzione Impostazioni per seguire le impostazioni generali.

I controlli, il tuo profilo e le bozze preparate in anticipo usano ciascuno il proprio modello.

## Limiti

Se il tuo piano ha limiti di utilizzo, per esempio i limiti di 5 ore e settimanali di un piano ChatGPT o Claude, vedrai quanto è stato utilizzato e quando si azzera ciascun limite. Consultare queste informazioni non consuma il tuo piano.

## Spazio per le tue chat

Il lavoro in background lascia spazio alle tue chat. Si mette in pausa quando raggiunge circa il 65% del limite di 5 ore. Il controllo dei nuovi messaggi continua fino a circa il 90% del limite settimanale; le altre attività usano circa un settimo del limite settimanale al giorno. Un accesso senza limiti, come una chiave API, non viene mai messo in pausa.

Se GPT Astra è il tuo modello principale, il lavoro in background usa il modello Sol idoneo più recente dello stesso provider presente nell’elenco. Se non c’è un modello Sol, la tua Machine ne aggiunge uno quando ne trova uno idoneo. Fino ad allora, oppure se rimuovi l’unico modello Sol, il lavoro in background continua a usare il modello principale. Astra non viene usato come modello di riserva per il lavoro in background. Le tue chat continuano a usare il modello che hai scelto.

Con un accesso a ChatGPT e una versione di OpenClaw precedente a 2026.11.10, quando possibile il lavoro in background usa GPT-6.1 Sol al posto di GPT-6.2 Sol. In questa versione, GPT-6.2 Sol non riutilizza le istruzioni memorizzate nella cache, quindi consuma una quantità maggiore del tuo piano.

Prima di un controllo, un modello più piccolo (GPT-6 Luna con ChatGPT, Haiku con Claude) mette da parte newsletter, promozioni e avvisi delle app che chiaramente non richiedono attenzione, così i controlli consumano meno del tuo piano. Questi messaggi restano consultabili. I messaggi scritti da una persona, una fattura, un avviso di sicurezza o un codice di accesso vengono sempre controllati.

## Prima di raggiungere un limite

Se il tuo piano ChatGPT ha azzeramenti disponibili, in Attività compare una breve notifica quando il lavoro in background rallenta: intorno al 65% del limite di 5 ore o al 90% del limite settimanale. Indica quanto è stato utilizzato e quanti azzeramenti restano. **Usa un azzeramento** azzera i limiti dopo la tua conferma. × nasconde la notifica fino all’azzeramento del limite. Se non hai azzeramenti disponibili, non compare nulla.

Su una Machine ospitata, la tua Machine rileva e usa gli azzeramenti quando Codex sulla tua Machine ha effettuato l’accesso allo stesso account ChatGPT. Fino ad allora, in Attività e nelle Impostazioni compare **Attiva i ripristini**. Apre il passaggio di Codex nella pagina di configurazione, dove puoi accedere con un codice, come fai per ChatGPT.

## Quando raggiungi un limite

In cima alla dashboard compare il limite raggiunto e quando si azzera. Il lavoro resta in attesa, poi riprende da dove si era interrotto. Non perdi nulla. Se il tuo piano ChatGPT prevede azzeramenti, **Usa un azzeramento** azzera i limiti. Su una Machine ospitata senza accesso a Codex, **Attiva i ripristini** apre invece la pagina di configurazione. Altrimenti, **Vedi gli azzeramenti in ChatGPT** apre la pagina di ChatGPT.

Se raggiungi il limite prima del primo controllo, Attività te lo segnala e il primo controllo si avvia automaticamente quando il limite si azzera. Se l’account associato a una chiave API non ha più crediti, ricarica il credito presso il provider: il primo controllo si avvia automaticamente entro pochi minuti. Una chiave API senza limiti di utilizzo consultabili, come una chiave Gemini gratuita, viene considerata limitata se il provider continua a rifiutarla. In tal caso, il lavoro resta in attesa per mezz’ora tra un tentativo e l’altro.

I limiti di una chiave gratuita sono troppo bassi per la tua Machine, e aspettare non risolve il problema. Quando una chiave gratuita, o una chiave Gemini che non supera un breve test, raggiunge il limite, **Serve il tuo intervento** mostra «La tua chiave IA raggiunge continuamente i limiti, come succede con le chiavi gratuite». Usa una chiave con la fatturazione attiva. Su una Machine ospitata, **Scegli la tua IA** apre La tua IA e **Usa l’IA inclusa** permette di passare subito all’IA inclusa.

Se la tua IA non risponde in tempo al breve test o OpenClaw è ancora in avvio, in Attività compare «La tua IA non ha ancora risposto. Riproverà tra qualche minuto». Non devi fare nulla: il test viene ripetuto automaticamente.

Se il provider della tua IA rifiuta la chiave API o il pagamento prima del primo controllo, per esempio perché la chiave è stata eliminata, il primo controllo resta in attesa. **Serve il tuo intervento** mostra «La tua chiave API ha smesso di funzionare. Controlla il credito, aggiungi una nuova chiave o usa un’altra IA».

Su una Machine ospitata, **Scegli la tua IA** apre La tua IA, dove puoi incollare una nuova chiave, mentre **Usa l’IA inclusa** permette di passare subito all’IA inclusa. Quando la nuova chiave risponde a un breve test, il primo controllo si avvia automaticamente.

Per gli altri limiti, una Machine ospitata che offre l’IA inclusa, una volta raggiunto il limite, ti chiede: «Hai raggiunto il limite di ChatGPT. Vuoi continuare con l’IA inclusa fino all’azzeramento?». **Usa l’IA inclusa** permette al lavoro di riprendere subito. Lo stesso avviso compare nel passaggio IA della pagina di configurazione.

Il tuo modello resta quello principale: l’IA inclusa lo sostituisce solo finché dura il limite e la dashboard mostra «Uso l’IA inclusa fino all’azzeramento del tuo limite di ChatGPT alle 18:30». Dopo l’azzeramento, il tuo modello riprende automaticamente. Quando esaurisci l’utilizzo incluso del mese, il lavoro resta in attesa come prima.

Quando l’IA inclusa è il tuo modello principale e hai esaurito l’utilizzo mensile, il lavoro resta in attesa fino al mese successivo e in cima alla dashboard compare un avviso, per esempio «Limite di utilizzo dell’IA inclusa raggiunto. Si azzera il 1 gennaio». Per continuare prima di allora, passa al tuo modello in **Impostazioni**, **Modello**.

## Con un modello di riserva

Se la tua Machine ha un modello di riserva associato a un altro piano o provider, subentra quando raggiungi un limite e il lavoro non resta in attesa. In cima alla dashboard compare «Limite di ChatGPT raggiunto, uso il tuo modello di riserva». Se il modello di riserva smette di funzionare, il lavoro torna a essere messo in pausa.

Se il servizio IA di un’attività è sovraccarico o smette di rispondere per poco, l’attività continua con un modello di riserva funzionante che hai configurato, anche se ha già iniziato a usare gli strumenti. Se non c’è un modello di riserva funzionante, resta in attesa e riprova per un massimo di sei ore. Le nuove attività continuano ad avviarsi con il modello che usi di solito.

## Cambia il modello principale

Il modello principale è quello usato dal resto di The Machine. Su una Machine ospitata, cambialo nella pagina di configurazione, sotto La tua IA, oppure con **Cambia metodo di accesso** sotto **IA**. Sul tuo computer, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) e la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
