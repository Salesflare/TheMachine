---
title: Modello
area: settings
summary: Quale modello IA risponde per te, quanto ragiona e quanta parte dei limiti del tuo piano ha usato.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: de5e77a04b52f393
---
In **Impostazioni**, **Modello** vedi quali modelli IA svolgono il tuo lavoro e come hai effettuato l’accesso, per esempio con ChatGPT. La riga di ogni modello indica a cosa serve: **Lettura e attività**, **Bozze** oppure **Lettura, attività e bozze** se un solo modello fa tutto.

Le IA con cui chatti, come Claude o ChatGPT collegata alla tua Machine, sono separate. Aggiungerne una, passare a un’altra o rimuoverla non cambia nulla qui. Vedi [Passare a un’altra IA o aggiungerne una](ai-connections.md#switch-or-add-an-ai).

## IA inclusa o tua

Se il tuo account ospitato lo consente, **IA** ti permette di scegliere **Inclusa** o **Il tuo modello**, e di cambiare scelta in qualsiasi momento. Per l’IA inclusa non serve effettuare l’accesso e vengono usati modelli più piccoli, adatti all’uso quotidiano: per le bozze viene usato GPT-6.1 Terra, per tutto il resto GPT-6 Luna. Il tuo modello usa i modelli più potenti del tuo piano. Mentre è attiva l’IA inclusa, una barra mostra quanto hai usato questo mese e quando si azzera.

La barra risulta piena quando ciò che resta del mese non basta per la prossima richiesta.

Con l’IA inclusa, vengono preparate in anticipo meno attività, con un ritmo che evita di esaurire il credito mensile.

**Il tuo modello** usa il tuo accesso a ChatGPT, Claude o un’altra IA. **Collega il tuo modello** apre la sezione La tua IA del tuo account, dove puoi effettuare l’accesso. Fino a quando non colleghi un tuo modello, l’IA inclusa continua a funzionare. Quando esaurisci il credito mensile incluso, compare anche **Collega il tuo modello**. Passare all’IA inclusa dopo aver raggiunto il limite del tuo piano ti permette di continuare subito: i limiti del tuo piano non si applicano all’IA inclusa.

Il tuo modello subentra solo dopo aver risposto a un messaggio di prova. Se non risponde, l’IA inclusa continua a funzionare e **IA** spiega il motivo, per esempio: «La tua IA non ha risposto in tempo» oppure «La tua IA ha raggiunto il limite di utilizzo». **Riprova** prova di nuovo a usare il tuo modello.

Se una Machine ospitata non ha un’IA funzionante, per esempio perché l’accesso a ChatGPT o Claude non è stato completato, lo trovi indicato sotto **Serve il tuo intervento**: **Accedi di nuovo** apre la sezione La tua IA, mentre **Usa l’IA inclusa** ti permette di riprendere il lavoro con un solo tocco.

Su una Machine ospitata con accesso a ChatGPT, il modello principale è GPT-6.2 Sol: risponde più rapidamente di GPT-6.1 Sol allo stesso prezzo.

Se il tuo accesso a ChatGPT scade, **Serve il tuo intervento** te lo segnala. Durante l’orario di lavoro, la tua Machine te lo comunica anche una volta tramite notifica sul telefono, Telegram ed email, in base alle tue impostazioni. **Accedi di nuovo** per riprendere il lavoro in background. Lo stesso avviso vale per gli accessi ad altri modelli.

Quando The Machine rinnova automaticamente il tuo accesso a ChatGPT, la riga mostra **Accesso mantenuto da The Machine**. Il rinnovo avviene in anticipo, in un momento tranquillo, mai mentre è in corso un’attività. Se la riga indica che il rinnovo non è attivo o continua a non riuscire, il tuo accesso funziona comunque e il team ne viene informato.

Su una Machine ospitata, l’accesso a Claude dura circa un anno. Con `claude auth login`, scade circa quattro settimane dopo l’accesso. Tre giorni prima, **Serve il tuo intervento** te lo segnala e ricevi un’email. Quando scade, ricevi una notifica e, se non è già stata inviata, anche quell’email. Fino a quando non accedi di nuovo, il lavoro in background resta in pausa. **Accedi di nuovo** risolve il problema in un solo passaggio e il lavoro riprende subito.

Un piano personale ChatGPT o Claude potrebbe usare le tue chat per l’addestramento per impostazione predefinita: **Disattiva l’addestramento con i tuoi dati** apre questa impostazione sul sito del provider, mentre **Fatto** nasconde la riga.

## Modello e ragionamento per le chat

In **Chat**, scegli il modello e il livello di ragionamento per le chat sulle attività e per l’Aiuto. Vedrai solo i modelli e i livelli disponibili con il tuo accesso.

Quando esce una versione più recente di un modello già presente nell’elenco, la tua Machine può aggiungerla al selettore. Controlla ogni giorno e dopo un aggiornamento o un accesso. Il modello selezionato resta invariato e un modello che rimuovi rimane rimosso. L’IA inclusa mantiene i propri modelli.

Più ragionamento aiuta a rispondere meglio alle domande difficili, ma rallenta le risposte e consuma più credito del tuo piano. **Ragionamento ultra** coinvolge assistenti per le domande più difficili e consuma più di tutti. Una nuova Machine parte con **Ragionamento basso**: buoni risultati consumando molto meno credito del tuo piano. Le modifiche si applicano dal messaggio successivo.

Per cambiare queste impostazioni solo per una chat, tocca il modello o il livello di ragionamento sotto la casella del messaggio. Scegli di nuovo l’opzione Impostazioni per seguire le impostazioni generali.

I controlli, il tuo profilo e le bozze preparate in anticipo mantengono il proprio modello.

## Limiti

Se il tuo piano ha limiti di utilizzo, come quelli di 5 ore e settimanali di un piano ChatGPT o Claude, vengono mostrati il credito usato e il momento in cui si azzera ciascun limite. Consultare le informazioni non consuma il credito del tuo piano.

## Spazio per le tue chat

Il lavoro in background lascia spazio alle tue chat. Si mette in pausa quando raggiungi circa il 65% del limite di 5 ore. Il controllo dei nuovi messaggi continua fino a circa il 90% del limite settimanale; le altre attività usano circa un settimo del limite settimanale al giorno. Un accesso senza limiti, come una chiave API, non comporta mai pause.

Se GPT Astra è il tuo modello principale, il lavoro in background usa il modello Sol idoneo più recente dello stesso provider presente nell’elenco. Se non c’è nessun modello Sol, la tua Machine ne aggiunge uno quando ne trova uno idoneo. Fino a quel momento, o se rimuovi l’unico Sol, il lavoro in background continua a usare il modello principale. Astra non viene usato come alternativa per il lavoro in background. Le tue chat continuano a usare il modello che hai scelto.

Con un accesso a ChatGPT e una versione di OpenClaw precedente a 2026.11.10, il lavoro in background usa GPT-6.1 Sol al posto di GPT-6.2 Sol, se disponibile. In quella versione, GPT-6.2 Sol non riutilizza le istruzioni memorizzate nella cache, quindi consuma più credito del tuo piano.

Prima di un controllo, un modello piccolo (GPT-6 Luna con ChatGPT, Haiku con Claude) mette da parte newsletter, promozioni e notifiche delle app che chiaramente non richiedono interventi, così i controlli consumano meno credito del tuo piano. Questi messaggi restano consultabili nella ricerca. Un messaggio scritto da una persona, una fattura, un avviso di sicurezza o un codice di accesso viene sempre controllato.

## Prima di raggiungere un limite

Se il tuo piano ChatGPT ha azzeramenti disponibili, Attività mostra un breve avviso quando il lavoro in background rallenta: intorno al 65% del limite di 5 ore o al 90% del limite settimanale. Indica quanto hai usato e quanti azzeramenti restano. **Usa un azzeramento** riavvia i limiti dopo la tua conferma. × nasconde l’avviso fino al successivo azzeramento del limite. Se non hai azzeramenti disponibili, non compare nessun nuovo avviso.

Su una Machine ospitata, la tua Machine può vedere e usare gli azzeramenti quando Codex sulla tua Machine ha effettuato l’accesso allo stesso account ChatGPT. Fino ad allora, Attività e Impostazioni mostrano **Attiva i ripristini**. Si apre la fase di Codex della pagina di configurazione, dove effettui l’accesso con un codice, come per ChatGPT.

## Quando raggiungi un limite

In cima alla dashboard viene indicato quale limite è stato raggiunto e quando si azzera. Il lavoro resta in attesa, poi riprende da dove si era interrotto. Non perdi nulla. Se il tuo piano ChatGPT ha azzeramenti disponibili, **Usa un azzeramento** riavvia i limiti. Su una Machine ospitata senza accesso a Codex, **Attiva i ripristini** apre invece la pagina di configurazione. Altrimenti, **Vedi gli azzeramenti in ChatGPT** apre la pagina di ChatGPT.

Se raggiungi il limite prima del primo controllo, Attività te lo segnala e il primo controllo parte automaticamente quando il limite si azzera. Se l’account associato a una chiave API ha esaurito il credito, aggiungine presso il tuo provider: il primo controllo partirà automaticamente entro pochi minuti. Una chiave API senza limiti di utilizzo consultabili, come una chiave Gemini gratuita, viene considerata limitata se il provider continua a rifiutarla: in questo caso, il lavoro resta in attesa per mezz’ora tra un tentativo e l’altro.

I limiti delle chiavi gratuite sono troppo bassi per la tua Machine e aspettare non risolve il problema. Quando una chiave gratuita, o una chiave Gemini che non supera un breve test, raggiunge il limite, **Serve il tuo intervento** mostra: «La tua chiave IA continua a raggiungere i limiti, come succede con le chiavi gratuite». Usa una chiave con la fatturazione attivata. Su una Machine ospitata, **Scegli la tua IA** apre la sezione La tua IA e **Usa l’IA inclusa** ti permette di passare all’IA inclusa con un solo tocco.

Se la tua IA non risponde in tempo al breve test o OpenClaw è ancora in fase di avvio, Attività mostra: «La tua IA non ha ancora risposto. Riprova tra qualche minuto». Non devi fare nulla: il test viene ripetuto automaticamente.

Se il provider della tua IA rifiuta la chiave API o il pagamento prima del primo controllo, per esempio perché la chiave è stata eliminata, il primo controllo resta in attesa. **Serve il tuo intervento** mostra: «La tua chiave API ha smesso di funzionare. Controlla il credito, aggiungi una nuova chiave o usa un’altra IA».

Su una Machine ospitata, **Scegli la tua IA** apre la sezione La tua IA, dove puoi incollare una nuova chiave, mentre **Usa l’IA inclusa** ti permette di passare all’IA inclusa con un solo tocco. Quando la nuova chiave supera un breve test, il primo controllo parte automaticamente.

Per gli altri limiti, una Machine ospitata che offre l’IA inclusa ti chiede, quando raggiungi il limite: «Hai raggiunto il limite di ChatGPT. Vuoi continuare con l’IA inclusa fino all’azzeramento?». **Usa l’IA inclusa** ti permette di riprendere subito il lavoro. Lo stesso messaggio compare nella fase IA della pagina di configurazione.

Il tuo modello resta quello principale: l’IA inclusa lo sostituisce solo per il tempo in cui il limite è attivo e la dashboard mostra: «Stai usando l’IA inclusa fino all’azzeramento del limite di ChatGPT alle 18:30». Dopo l’azzeramento, il tuo modello riprende automaticamente. Quando esaurisci il credito mensile dell’IA inclusa, il lavoro resta in attesa come prima.

Quando l’IA inclusa è il tuo modello principale e hai esaurito il credito mensile, il lavoro resta in attesa fino al mese successivo. In cima alla dashboard compare un avviso, per esempio: «Limite di utilizzo dell’IA inclusa raggiunto. Si azzera il 1° gennaio». Per continuare prima, passa al tuo modello da **Impostazioni**, **Modello**.

## Con un modello alternativo

Se la tua Machine ha un modello alternativo associato a un altro piano o provider, subentra quando raggiungi un limite e il lavoro non resta in attesa. In cima alla dashboard compare: «Limite di ChatGPT raggiunto, uso il modello alternativo». Se il modello alternativo smette di funzionare, il lavoro torna in pausa.

Se il servizio IA di un’attività è sovraccarico o smette brevemente di rispondere, l’attività prosegue usando un modello alternativo funzionante che hai configurato, anche se ha già iniziato a usare gli strumenti. Se non c’è un modello alternativo funzionante, resta in attesa e riprova per un massimo di sei ore. Le nuove attività continuano a partire con il modello che usi di solito.

## Cambiare il modello principale

Il modello principale è quello che usa il resto di The Machine. Su una Machine ospitata, puoi cambiarlo dalla pagina di configurazione, nella sezione La tua IA, oppure con **Cambia metodo di accesso** sotto **IA**. Sul tuo computer, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) e la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
