---
title: Modello
area: settings
summary: Quale modello di IA risponde per te, quanto ragiona e quanto ha consumato dei limiti del tuo piano.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 8cea10f01bcb6bb8
---
In **Impostazioni**, **Modello** puoi vedere quali modelli di IA svolgono il lavoro e come hai effettuato l’accesso, per esempio con ChatGPT. La riga di ogni modello indica a cosa serve: **Lettura e attività**, **Bozze** oppure **Lettura, attività e bozze** se un solo modello fa tutto.

Le IA con cui chatti, come Claude o ChatGPT collegati alla tua Machine, sono separate: aggiungerne una, cambiarla o rimuoverla non modifica nulla qui. Vedi [Cambiare o aggiungere un’IA](ai-connections.md#switch-or-add-an-ai).

## IA inclusa o un tuo modello

Se il tuo account ospitato lo consente, **IA** ti permette di scegliere **Inclusa** o **Il tuo modello** e di cambiare scelta quando vuoi. L’IA inclusa non richiede l’accesso e usa modelli più piccoli, adatti all’uso quotidiano: le bozze usano GPT-6.1 Terra, tutto il resto GPT-6 Luna. Il tuo modello usa i modelli più potenti del tuo piano. **IA** indica quale sta svolgendo il lavoro. Quando è attiva l’IA inclusa, una barra mostra quanto hai consumato questo mese e quando si azzera.

La barra è piena quando il credito rimanente per il mese non basta per la richiesta successiva.

Con l’IA inclusa vengono preparate meno attività in anticipo, a un ritmo che evita di esaurire il credito mensile.

**Il tuo modello** usa il tuo account ChatGPT, Claude o un’altra IA. **Collega il tuo modello** apre la sezione La tua IA del tuo account, dove puoi accedere. Finché non colleghi un tuo modello, **IA** lo indica e l’IA inclusa continua a funzionare. Quando esaurisci il credito mensile incluso e non hai ancora collegato una tua IA, compare anche **Collega il tuo modello**.

Passare all’IA inclusa dopo aver raggiunto il limite del tuo piano ti permette di continuare subito a lavorare: i limiti del tuo piano non si applicano all’IA inclusa.

Il tuo modello entra in funzione solo dopo aver risposto a un messaggio di prova. Se non risponde, l’IA inclusa continua a funzionare e **IA** spiega il motivo, per esempio «La tua IA non ha risposto in tempo» o «La tua IA ha raggiunto il limite di utilizzo». **Riprova** prova di nuovo a usare il tuo modello.

Se una Machine ospitata non ha un’IA funzionante, per esempio perché l’accesso a ChatGPT o Claude non è stato completato, in cima ad **Attività** compare un avviso: **Accedi di nuovo** apre la sezione La tua IA, mentre **Usa l’IA inclusa** avvia il lavoro con un solo tocco.

Su una Machine ospitata con accesso a ChatGPT, il modello principale è GPT-6.2 Sol: risponde più velocemente di GPT-6.1 Sol allo stesso prezzo.

Se scade l’accesso a ChatGPT, compare **Serve il tuo intervento**. Se prima avevi usato l’IA inclusa su questa Machine, continuerà a svolgere il lavoro finché non accedi di nuovo.

Durante l’orario di lavoro, la tua Machine te lo comunica una volta con una notifica sul telefono, su Telegram e via email, secondo le tue impostazioni. Se dopo tre giorni hai ancora effettuato la disconnessione, ricevi un’altra email con il numero di messaggi in attesa. **Accedi di nuovo** fa ripartire il lavoro in background. Lo stesso avviso vale per gli accessi agli altri modelli.

Se The Machine rinnova automaticamente il tuo accesso a ChatGPT, la riga indica **Accesso mantenuto da The Machine**. Il rinnovo avviene in anticipo, in un momento tranquillo, mai mentre è in corso un’attività. Se la riga indica che il rinnovo non è attivo o continua a non riuscire, il tuo accesso funziona comunque e il team ne viene informato.

Su una Machine ospitata, l’accesso a Claude dura circa un anno. Con `claude auth login`, scade circa quattro settimane dopo aver effettuato l’accesso. Tre giorni prima della scadenza compare **Serve il tuo intervento** e ricevi un’email. Quando l’accesso scade, ricevi una notifica e anche l’email, se non era già stata inviata. Il lavoro in background resta in attesa finché non accedi di nuovo. **Accedi di nuovo** risolve il problema in un solo passaggio e il lavoro riprende subito.

Un piano personale ChatGPT o Claude potrebbe usare per impostazione predefinita le tue chat per l’addestramento: **Disattiva l’addestramento con i tuoi dati** apre questa impostazione sul sito del provider, mentre **Fatto** nasconde la riga.

## Accesso diretto a ChatGPT

Con un piano ChatGPT puoi accedere a The Machine stessa da **Impostazioni**, **Modello**. Le tue richieste vengono inviate direttamente a ChatGPT, così ricevi risposte prima: risposte in chat, domande in Cerca e Aiuto e modifiche a una bozza. Come prima, il consumo viene conteggiato nel tuo piano ChatGPT. La funzione è disponibile solo con ChatGPT Go, Plus, Pro o Business, non con un piano gratuito.

Se la tua Machine usa già il tuo piano ChatGPT, una scheda in **Attività** potrebbe chiederti di accedere ancora una volta. Fino ad allora, tutto continua a funzionare come adesso. **Più tardi** nasconde la scheda per una settimana, per alcune volte; il pulsante resta in **Impostazioni**, **Modello**.

Dopo l’accesso, la tua Machine passa automaticamente a ChatGPT. Se il tuo piano non include un modello che hai scelto, o se qualcuno della tua famiglia fa domande alla tua Machine, continuerà a funzionare come prima e **Impostazioni**, **Modello** spiegherà il motivo.

Se ChatGPT interrompe l’accesso, la tua Machine torna a funzionare come prima e ti chiede di accedere di nuovo.

Con **Anche per il lavoro che svolge da sola** scegli se usare questo accesso anche per le verifiche, i briefing e le bozze.

La tua domanda e i messaggi necessari per rispondere vengono inviati a OpenAI. Se attivi l’opzione, vengono inviati anche i contenuti che legge per le verifiche, i briefing e le bozze. Le domande che qualcuno della tua famiglia fa alla tua Machine non usano mai questo accesso.

L’accesso avviene sulla pagina di ChatGPT. Nell’app di The Machine, sul telefono o sul computer, e sul computer su cui gira la tua Machine, l’accesso viene ripristinato automaticamente. In un altro browser, copia un indirizzo alla fine della procedura: dopo aver confermato, vedrai una pagina che non si apre. Copiane l’indirizzo e incollalo in **Impostazioni**, **Modello**.

L’accesso viene salvato solo sul computer o sul server su cui gira la tua Machine. Dopo aver effettuato l’accesso, puoi vedere che è attivo e uscire da qualsiasi dispositivo.

Un piano ChatGPT Business richiede prima un’impostazione: un amministratore globale deve aprire [questa pagina](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) e impostare **Usa il piano ChatGPT** su **Consentito**. Fino ad allora, ChatGPT indica che la tua organizzazione limita l’accesso. Non hai i permessi di amministrazione? **Copia una nota per loro** contiene il testo da inviare. Poi accedi di nuovo.

Dopo aver effettuato l’accesso, **Anche per il lavoro che svolge da sola** è una seconda opzione, disattivata finché non la attivi: riguarda le verifiche, i briefing e le bozze che prepara. Anche i messaggi per queste attività vengono inviati a OpenAI.

**Gestisci l’utilizzo** apre le impostazioni di ChatGPT, dove puoi vedere quanto hanno usato le tue app e impostare un limite per ciascuna. Quando compare **Limite di utilizzo raggiunto**, le risposte restano in attesa finché ChatGPT non ha di nuovo disponibilità.

**Esci** termina la sessione anche sul computer. L’altro accesso a ChatGPT resta invariato.

## Modello e ragionamento per le chat

In **Chat** scegli il modello e il livello di ragionamento per le chat delle tue attività e per Aiuto. Puoi vedere solo i modelli e i livelli disponibili con il tuo accesso.

Quando esce una versione più recente di un modello già presente nell’elenco, la tua Machine può aggiungerla al selettore. Controlla ogni giorno e dopo un aggiornamento o un nuovo accesso. Il modello attuale resta selezionato e quelli che rimuovi non vengono aggiunti di nuovo. L’IA inclusa usa i propri modelli.

Più ragionamento aiuta a rispondere meglio alle domande difficili, ma richiede più tempo e consuma una parte maggiore del tuo piano. **Ragionamento ultra** coinvolge assistenti per le domande più difficili e consuma più di tutti gli altri livelli. Una nuova Machine inizia con **Ragionamento basso**: offre buoni risultati consumando molto meno del tuo piano. Le modifiche si applicano dal messaggio successivo.

Per cambiare il modello o il livello di ragionamento in una sola chat, tocca il modello o il livello sotto la casella del messaggio. Scegli di nuovo l’opzione delle Impostazioni per seguire quelle impostazioni.

Le verifiche, il tuo profilo e le bozze preparate in anticipo continuano a usare il proprio modello.

## Limiti

Se il tuo piano ha limiti di utilizzo, come i limiti di 5 ore e settimanali di un piano ChatGPT o Claude, puoi vedere quanto è stato usato e quando si azzera ciascun limite. Consultare questa schermata non consuma il tuo piano.

## Spazio per le tue chat

Il lavoro in background lascia spazio alle tue chat. Si mette in pausa quando viene raggiunto circa il 65% del limite di 5 ore. Le verifiche dei nuovi messaggi continuano fino a circa il 90% del limite settimanale; il resto del lavoro usa circa un settimo del limite settimanale al giorno. Un accesso senza limiti, per esempio con una chiave API, non viene mai messo in pausa.

Se GPT Astra è il tuo modello principale, il lavoro in background usa il modello Sol idoneo più recente presente nel tuo elenco, dello stesso provider. Se l’elenco non contiene un modello Sol, la tua Machine ne aggiunge uno quando ne trova uno idoneo. Fino ad allora, o se rimuovi l’unico modello Sol, il lavoro in background continua a usare il modello principale. Astra non viene usato come modello di riserva per il lavoro in background. Le tue chat continuano a usare il modello che hai scelto.

Con un accesso a ChatGPT e una versione di OpenClaw precedente a 2026.11.10, il lavoro in background usa GPT-6.1 Sol invece di GPT-6.2 Sol, quando è consentito. In questa versione, GPT-6.2 Sol non riutilizza le istruzioni memorizzate nella cache e quindi consuma di più del tuo piano.

Prima di una verifica, un modello piccolo (GPT-6 Luna con ChatGPT, Haiku con Claude) mette da parte newsletter, promozioni e avvisi delle app che chiaramente non richiedono interventi, riducendo il consumo del tuo piano. Restano comunque consultabili. I messaggi scritti da una persona, una fattura, un avviso di sicurezza o un codice di accesso vengono sempre controllati.

## Prima di raggiungere un limite

Se il tuo piano ChatGPT ha azzeramenti disponibili, in **Attività** compare una breve notifica quando il lavoro in background rallenta: circa al 65% del limite di 5 ore o al 90% del limite settimanale. Indica quanto è stato usato e quanti azzeramenti restano. **Usa un azzeramento** azzera i limiti dopo la tua conferma. × nasconde la notifica finché il limite non si azzera. Se non hai azzeramenti disponibili, non compare nulla.

Su una Machine ospitata, la tua Machine può vedere e usare gli azzeramenti quando Codex sulla tua Machine ha effettuato l’accesso allo stesso account ChatGPT. Fino ad allora, in Attività e nelle Impostazioni compare **Attiva i ripristini**. Apre il passaggio Codex nella pagina di configurazione, dove accedi con un codice, come per l’accesso a ChatGPT.

## Quando raggiungi un limite

In cima alla dashboard compare il limite raggiunto e l’orario in cui si azzera. Il lavoro resta in attesa, poi riprende da dove si era interrotto. Non perdi nulla. Se il tuo piano ChatGPT ha azzeramenti disponibili, **Usa un azzeramento** azzera i limiti. Su una Machine ospitata senza accesso a Codex, **Attiva i ripristini** apre invece la pagina di configurazione. In caso contrario, **Vedi gli azzeramenti in ChatGPT** apre la pagina di ChatGPT.

Se raggiungi il limite prima del primo controllo, in Attività compare un avviso e il primo controllo si avvia automaticamente quando il limite si azzera. Se l’account della chiave API non ha più crediti, aggiungine tramite il provider: il primo controllo si avvierà automaticamente entro pochi minuti. Una chiave API senza limiti di utilizzo consultabili, come una chiave Gemini gratuita, viene considerata limitata se il provider continua a rifiutarla: in questo caso il lavoro resta in attesa per mezz’ora tra un tentativo e l’altro.

I limiti delle chiavi gratuite sono troppo bassi per la tua Machine e aspettare non risolve il problema. Quando una chiave gratuita, o una chiave Gemini che non riesce a completare un breve test, raggiunge il limite, compare **Serve il tuo intervento** con il messaggio «La tua chiave IA continua a raggiungere i limiti, come succede con le chiavi gratuite». Usa una chiave con la fatturazione attiva. Su una Machine ospitata, **Scegli la tua IA** apre la sezione La tua IA e **Usa l’IA inclusa** consente di passare all’IA inclusa con un solo tocco.

Se la tua IA non risponde in tempo al breve test o è ancora in fase di avvio, in Attività compare «La tua IA non ha ancora risposto. Ci riprova tra qualche minuto». Non devi fare nulla: il test viene ripetuto automaticamente.

Se il provider della tua IA rifiuta la chiave API o il pagamento prima del primo controllo, per esempio perché la chiave è stata eliminata, il primo controllo resta in attesa. **Serve il tuo intervento** mostra il messaggio «La tua chiave API ha smesso di funzionare. Controlla i crediti, aggiungi una nuova chiave o usa un’altra IA».

Su una Machine ospitata, **Scegli la tua IA** apre la sezione La tua IA, dove puoi incollare una nuova chiave, e **Usa l’IA inclusa** consente di passare all’IA inclusa con un solo tocco. Quando la nuova chiave risponde a un breve test, il primo controllo si avvia automaticamente.

Per gli altri limiti, una Machine ospitata che offre l’IA inclusa ti chiede cosa fare quando raggiungi il limite: «Hai raggiunto il limite di ChatGPT. Vuoi continuare con l’IA inclusa fino al ripristino?». **Usa l’IA inclusa** ti permette di continuare subito a lavorare. In **IA** puoi anche leggere «Il tuo accesso funziona. Il limite si azzera alle 16:30». Non devi accedere di nuovo per superare un limite.

Dopo aver effettuato di nuovo l’accesso a ChatGPT o Claude, **IA** verifica che funzioni con una breve domanda. Poi indica «Funziona» oppure spiega il problema. Dopo l’accesso a ChatGPT, la tua Machine deve prima riavviarsi, un’operazione che richiede circa un minuto.

Il tuo modello resta quello principale: l’IA inclusa lo sostituisce solo finché dura il limite. Sulla dashboard compare «Uso l’IA inclusa finché il limite di ChatGPT non si azzera alle 18:30». Dopo il ripristino, il tuo modello riprende automaticamente. Una volta esaurito il credito mensile incluso, il limite torna a bloccare il lavoro come prima.

Quando esaurisci l’IA inclusa per il mese e hai anche effettuato l’accesso a ChatGPT o Claude, sarà quest’ultimo a svolgere il lavoro fino al mese successivo. In cima alla dashboard compare un messaggio, per esempio «L’IA inclusa è esaurita fino al 1 gen. ChatGPT svolgerà il lavoro fino ad allora». Poi l’IA inclusa torna disponibile automaticamente. Una chiave API subentra solo se era già usata per il modello principale.

**Smetti di usare ChatGPT** interrompe questa modalità anche nei mesi successivi. Puoi riattivarla in **Impostazioni**, **Modello**.

Se non hai una tua IA o anche la tua ha raggiunto il limite, il lavoro resta in attesa. In cima alla dashboard compare un messaggio, per esempio «Il limite di utilizzo dell’IA inclusa è stato raggiunto. Si azzera il 1 gen». La notifica potrebbe comparire con uno o due minuti di ritardo.

## Con un modello di riserva

Se la tua Machine ha un modello di riserva collegato a un altro piano o provider, subentra quando raggiungi un limite e il lavoro non resta in attesa. In cima alla dashboard compare «Limite ChatGPT raggiunto, uso il modello di riserva». Se il modello di riserva smette di funzionare, il lavoro torna in pausa.

Se il servizio IA di un’attività è sovraccarico o smette brevemente di rispondere, l’attività continua con un modello di riserva funzionante che hai configurato, anche se ha già iniziato a usare strumenti. Senza un modello di riserva funzionante, resta in attesa e riprova per un massimo di sei ore. Le nuove attività continuano ad avviarsi con il modello che usi di solito.

## Cambiare il modello principale

Il modello principale è quello usato dal resto di The Machine. Su una Machine ospitata, puoi cambiarlo nella pagina di configurazione, in La tua IA, oppure con **Cambia la tua IA** sotto il modello. Sul tuo computer, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) e la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
