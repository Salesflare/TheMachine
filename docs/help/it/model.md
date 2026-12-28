---
title: Modello
area: settings
summary: Quale modello di IA risponde per te, quanto ragiona e quanto ha consumato dei limiti del tuo piano.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: db27d315713fcd0d
---
In **Impostazioni**, **Modello** puoi vedere quali modelli di IA svolgono il tuo lavoro e come hai effettuato l’accesso, per esempio con ChatGPT. La riga di ogni modello indica a cosa serve: **Lettura e attività**, **Bozze** o **Lettura, attività e bozze** se un solo modello si occupa di tutto. Se il tuo piano ChatGPT o Claude non include il modello scelto, il lavoro viene svolto dal modello successivo più piccolo disponibile nel tuo piano, e la riga indica quale.

Le IA con cui chatti, come Claude o ChatGPT collegati alla tua Machine, sono indipendenti: aggiungerle, cambiarle o rimuoverle non modifica nulla qui. Vedi [Cambia o aggiungi un’IA](ai-connections.md#switch-or-add-an-ai).

## IA inclusa o il tuo modello

Se il tuo account ospitato lo consente, **IA** ti permette di scegliere **Inclusa** o **Il tuo modello** e di cambiare scelta in qualsiasi momento. L’IA inclusa non richiede l’accesso e usa modelli più piccoli, adatti all’uso quotidiano: per le bozze usa GPT-6.1 Terra, per tutto il resto GPT-6 Luna. Il tuo modello usa i modelli più potenti del tuo piano. **IA** indica quale modello svolge il lavoro. Quando è attiva l’IA inclusa, una barra mostra quanto hai usato questo mese e quando si azzera.

La barra risulta piena quando il credito rimasto per il mese non basta per la richiesta successiva.

Con l’IA inclusa, vengono preparate in anticipo meno attività, distribuite nel tempo in modo da non esaurire mai il credito mensile.

**Il tuo modello** usa il tuo accesso a ChatGPT, Claude o un’altra IA. **Collega il tuo modello** apre la sezione La tua IA nel tuo account, dove puoi effettuare l’accesso. Finché non colleghi un tuo modello, **IA** lo indica e l’IA inclusa continua a funzionare. Quando il credito mensile incluso è esaurito e non hai ancora collegato una tua IA, vedrai anche **Collega il tuo modello**.

Passare all’IA inclusa dopo aver raggiunto il limite del tuo piano ti permette di riprendere subito il lavoro: i limiti del tuo piano non si applicano all’IA inclusa.

Il tuo modello entra in funzione solo dopo aver risposto a un messaggio di prova. Se non risponde, l’IA inclusa continua a funzionare e **IA** spiega il motivo, per esempio «La tua IA non ha risposto in tempo» oppure «La tua IA ha raggiunto il limite di utilizzo». **Riprova** prova di nuovo a usare il tuo modello.

Se una Machine ospitata non ha un’IA funzionante, per esempio perché l’accesso a ChatGPT o Claude non è andato a buon fine, in cima ad **Attività** compare un avviso: **Accedi di nuovo** ti fa accedere direttamente da lì, mentre **Usa l’IA inclusa** fa ripartire il lavoro con un solo tocco.

Su una Machine ospitata con accesso a ChatGPT, il modello principale è GPT-6.2 Sol: risponde più velocemente di GPT-6.1 Sol allo stesso prezzo.

Se termina il tuo accesso a ChatGPT, **Serve il tuo intervento** te lo segnala. Se in precedenza hai usato l’IA inclusa su questa Machine, questa svolge il lavoro finché non accedi di nuovo.

Durante il tuo orario di lavoro, la tua Machine ti avvisa una volta tramite notifica sul telefono, Telegram ed email, in base alle tue impostazioni. Se dopo tre giorni hai ancora effettuato la disconnessione, riceverai un’altra email con il numero di messaggi in attesa. **Accedi di nuovo** apre la dashboard con l’accesso già pronto e riattiva il lavoro in background. Lo stesso avviso viene mostrato se termina l’accesso ad altri modelli.

Se The Machine rinnova automaticamente il tuo accesso a ChatGPT, la riga mostra **Accesso mantenuto da The Machine**. Il rinnovo avviene in anticipo, in un momento tranquillo e mai mentre è in corso un’attività. Se la riga indica che il rinnovo non è attivo o continua a non riuscire, il tuo accesso funziona comunque e il team ne viene informato.

Su una Machine ospitata, l’accesso a Claude dura circa un anno. Con `claude auth login`, termina circa quattro settimane dopo l’accesso. Tre giorni prima, **Serve il tuo intervento** te lo segnala e ricevi un’email. Quando l’accesso termina, ricevi una notifica e, se non è già stata inviata, anche l’email. Il lavoro in background resta in attesa finché non accedi di nuovo.

**Accedi di nuovo** ti guida un passaggio alla volta: **Apri Claude**, poi incolla il codice che appare. La tua Machine pone a Claude una breve domanda e ti dice se funziona. Se interrompi la procedura a metà o il codice viene rifiutato, l’accesso precedente resta invariato.

Un piano personale ChatGPT o Claude potrebbe usare le tue chat per l’addestramento per impostazione predefinita: **Disattiva l’addestramento con i tuoi dati** apre questa impostazione presso il provider e **Fatto** nasconde la riga.

## Quando OpenClaw svolge parte del lavoro

Su una Machine che gestisci tu, se OpenClaw è attivo, The Machine svolge il proprio lavoro e OpenClaw dà una mano. Se un tipo di lavoro, come le routine o la lettura dei nuovi messaggi, non riesce due volte di seguito, OpenClaw se ne occupa per un giorno. In **Impostazioni**, **Modello** puoi vedere di quale lavoro si occupa e quando The Machine riproverà a svolgerlo da sola: dopo un giorno o al prossimo aggiornamento.

Un limite di utilizzo, un accesso terminato, l’assenza di connessione a Internet o un tuo **Ferma** non sono considerati errori. Se hai attivato o disattivato `own_loop` tu stesso in `config.json`, la tua scelta resta invariata. Vedi [Lavorare senza OpenClaw](without-openclaw.md).

## Connessione diretta a ChatGPT

Se hai un piano ChatGPT, puoi accedere per The Machine stessa in **Impostazioni**, **Modello**. Le tue richieste vengono inviate direttamente a ChatGPT, così ricevi prima le risposte: risposte, domande in Cerca e Aiuto e modifiche a una bozza. Come prima, il loro utilizzo conta per il tuo piano ChatGPT. Questa opzione è disponibile solo con ChatGPT Go, Plus, Pro o Business, non con un piano gratuito.

Se la tua Machine sta già usando il tuo piano ChatGPT, una scheda in **Attività** potrebbe chiederti di accedere un’altra volta. Fino ad allora, tutto continua a funzionare come ora. **Più tardi** nasconde la scheda per una settimana, per alcune volte; il pulsante resta disponibile in **Impostazioni**, **Modello**.

Dopo l’accesso, la tua Machine passa automaticamente a questa modalità. Se il tuo piano non include un modello che hai scelto, o se qualcuno della tua famiglia fa domande alla tua Machine, tutto resta com’è e **Impostazioni**, **Modello** spiega il motivo.

Se ChatGPT termina l’accesso, la tua Machine torna al funzionamento precedente e ti chiede di accedere di nuovo.

In **Anche per il lavoro che svolge da sola** puoi scegliere se usare questo accesso anche per revisioni, sintesi e bozze.

La tua domanda e i messaggi necessari per rispondere vengono inviati a OpenAI. Se l’opzione è attiva, vengono inviati anche i contenuti che legge per preparare revisioni, sintesi e bozze. Le domande di chi fa parte della tua Fleet di famiglia non usano mai questo accesso.

L’accesso avviene sulla pagina di ChatGPT. Nell’app di The Machine, sul telefono o sul computer, e sul computer su cui gira la tua Machine, l’accesso viene ripristinato automaticamente. In un altro browser, alla fine devi copiare un indirizzo: dopo che dai il consenso, appare una pagina che non si apre. Copia il suo indirizzo e incollalo nella finestra che lo aspetta. Hai chiuso la finestra? **Mostra**, in **Impostazioni**, **Modello**, la riapre.

L’accesso viene conservato solo sul computer o sul server su cui gira la tua Machine. Una volta effettuato l’accesso, puoi vederlo e disconnetterti da qualsiasi dispositivo.

Per usare un piano ChatGPT Business serve prima modificare un’impostazione: un amministratore globale deve aprire [questa pagina](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) e impostare **Use ChatGPT plan** su **Allowed**. Fino ad allora, ChatGPT indica che la tua organizzazione limita l’accesso. Non sei l’amministratore? **Copia una nota per loro** contiene il testo da inviargli. Poi accedi di nuovo.

Dopo l’accesso, **Anche per il lavoro che svolge da sola** è una seconda opzione, disattivata finché non la attivi. Riguarda le revisioni, le sintesi e le bozze che prepara. Anche i messaggi necessari per queste attività vengono inviati a OpenAI.

**Gestisci l’utilizzo** apre le impostazioni di ChatGPT, dove puoi vedere cosa hanno usato le tue app e impostare un limite per ciascuna. Quando appare **Limite di utilizzo raggiunto**, le risposte restano in attesa finché ChatGPT non ha di nuovo credito disponibile.

**Esci** termina l’accesso qui e sul tuo computer. Gli altri accessi a ChatGPT restano invariati.

## Modello e ragionamento per le chat

In **Chat** scegli il modello e il livello di ragionamento per le chat delle tue attività e per Aiuto. Vedrai solo i modelli e i livelli disponibili con il tuo accesso.

Quando esce una versione più recente di un modello già presente nell’elenco, la tua Machine può aggiungerla al selettore. Lo controlla ogni giorno e dopo un aggiornamento o un accesso. Il modello attuale resta selezionato e un modello che rimuovi non viene aggiunto di nuovo. L’IA inclusa mantiene i propri modelli.

Un ragionamento più approfondito migliora le risposte alle domande difficili, ma richiede più tempo e consuma più credito del tuo piano. **Ragionamento ultra** usa assistenti per le domande più difficili e consuma più di tutti. Una nuova Machine parte da **Ragionamento basso**: offre buoni risultati consumando molto meno credito del tuo piano. Le modifiche si applicano dal messaggio successivo.

Per cambiare le impostazioni di una sola chat, tocca il modello o il livello di ragionamento sotto la casella del messaggio. Scegli di nuovo l’opzione Impostazioni per seguire le impostazioni generali.

I controlli, il tuo profilo e le bozze preparate in anticipo mantengono il proprio modello.

## Limiti

Se il tuo piano prevede limiti di utilizzo, come i limiti di 5 ore e settimanali dei piani ChatGPT o Claude, puoi vedere quanto hai usato e quando si azzera ciascun limite. La lettura non consuma il credito del tuo piano.

## Spazio per le tue chat

Il lavoro in background lascia spazio alle tue chat. Si interrompe quando raggiunge circa il 65% del limite di 5 ore. I controlli dei nuovi messaggi continuano fino a circa il 90% del limite settimanale; le altre attività usano circa un settimo del limite settimanale al giorno. Un accesso senza limiti, come una chiave API, non viene mai messo in pausa.

Se GPT Astra è il tuo modello principale, il lavoro in background usa il modello Sol idoneo più recente dello stesso provider presente nel tuo elenco. Se non c’è nessun modello Sol nell’elenco, la tua Machine ne aggiunge uno quando trova un modello idoneo. Fino ad allora, o se rimuovi l’unico Sol, il lavoro in background continua a usare il modello principale. Astra non viene usato come modello di riserva per il lavoro in background. Le tue chat continuano a usare il modello che hai scelto.

Se hai effettuato l’accesso a ChatGPT e usi OpenClaw in una versione precedente alla 2026.11.10, quando è consentito il lavoro in background usa GPT-6.1 Sol al posto di GPT-6.2 Sol. In questa versione, GPT-6.2 Sol non riutilizza le istruzioni memorizzate nella cache e quindi consuma più credito del tuo piano.

Prima di un controllo, un modello più piccolo (GPT-6 Luna con ChatGPT, Haiku con Claude) filtra newsletter, promozioni e notifiche delle app che chiaramente non richiedono attenzione, così i controlli consumano meno credito del tuo piano. Questi messaggi restano ricercabili. I messaggi scritti da una persona, una fattura, un avviso di sicurezza o un codice di accesso vengono sempre controllati.

## Prima di raggiungere un limite

Se il tuo piano ChatGPT ha azzeramenti disponibili, in Attività appare una breve notifica quando il lavoro in background rallenta: a circa il 65% del limite di 5 ore o al 90% di quello settimanale. Indica quanto hai usato e quanti azzeramenti ti restano. **Usa un azzeramento** azzera i limiti dopo la tua conferma. × nasconde la notifica finché il limite non si azzera. Se non hai azzeramenti disponibili, non appare nulla di nuovo.

Su una Machine ospitata, la tua Machine può vedere e usare gli azzeramenti dopo che Codex sulla tua Machine ha effettuato l’accesso allo stesso account ChatGPT. Fino ad allora, in Attività e in Impostazioni appare **Attiva i ripristini**. Ti fa accedere a Codex con un codice, come per l’accesso a ChatGPT.

## Quando raggiungi un limite

In cima alla dashboard appare il limite raggiunto e quando si azzera. Il lavoro resta in attesa, poi riprende da dove si era interrotto. Non perdi nulla. Se il tuo piano ChatGPT ha azzeramenti disponibili, **Usa un azzeramento** azzera i limiti. Su una Machine ospitata senza accesso a Codex, **Attiva i ripristini** ti fa prima accedere a Codex. Altrimenti, **Vedi gli azzeramenti in ChatGPT** apre la pagina di ChatGPT.

Se raggiungi il limite prima di dare una prima occhiata, in Attività appare un avviso e la prima occhiata si avvia automaticamente quando il limite si azzera. Se il credito dell’account associato a una chiave API è esaurito, aggiungi credito tramite il provider: la prima occhiata si avvia automaticamente entro pochi minuti. Una chiave API senza limiti di utilizzo consultabili, come una chiave Gemini gratuita, viene considerata limitata quando il provider continua a rifiutarla: in questo caso il lavoro aspetta mezz’ora tra un tentativo e l’altro.

I limiti delle chiavi gratuite sono troppo bassi per la tua Machine e aspettare non risolve il problema. Quando una chiave gratuita, o una chiave Gemini che non supera un breve test, raggiunge il limite, **Serve il tuo intervento** mostra «La tua chiave IA raggiunge continuamente i suoi limiti, come succede con le chiavi gratuite». Usa una chiave con la fatturazione attiva. Su una Machine ospitata, **Scegli la tua IA** apre La tua IA e **Usa l’IA inclusa** fa passare all’IA inclusa con un solo tocco.

Se la tua IA non risponde in tempo al breve test o sta ancora avviandosi, in Attività appare «La tua IA non ha ancora risposto. Riproverà tra qualche minuto». Non devi fare nulla: il test si ripete automaticamente.

Se il provider IA rifiuta la tua chiave API o la relativa fatturazione prima della prima occhiata, per esempio perché la chiave è stata eliminata, la prima occhiata resta in attesa. **Serve il tuo intervento** mostra «La tua chiave API non funziona più. Controlla il credito, aggiungi una nuova chiave o usa un’altra IA».

Su una Machine ospitata, **Scegli la tua IA** apre La tua IA, dove puoi incollare una nuova chiave, mentre **Usa l’IA inclusa** fa passare all’IA inclusa con un solo tocco. Quando la nuova chiave supera un breve test, la prima occhiata si avvia automaticamente.

Per gli altri limiti, una Machine ospitata che offre l’IA inclusa chiede una volta raggiunto il limite: «Hai raggiunto il limite di ChatGPT. Vuoi continuare con l’IA inclusa fino all’azzeramento?» **Usa l’IA inclusa** ti permette di riprendere subito il lavoro. In **IA** vedrai anche «Il tuo accesso funziona. Il limite si azzera alle 16:30». Non devi accedere di nuovo per un limite.

Dopo aver effettuato di nuovo l’accesso a ChatGPT o Claude, **IA** verifica che funzioni con una breve domanda. Ti dice «Funziona» oppure spiega il problema. Dopo l’accesso a ChatGPT, la tua Machine deve prima riavviarsi, un’operazione che richiede circa un minuto.

Il tuo modello resta quello principale: l’IA inclusa lo sostituisce solo per il tempo in cui dura il limite e la dashboard mostra «Uso l’IA inclusa fino all’azzeramento del limite di ChatGPT alle 18:30». Dopo l’azzeramento, il tuo modello riprende automaticamente. Una volta esaurito il credito mensile incluso, il limite torna a bloccare il lavoro come prima.

Quando il credito mensile dell’IA inclusa è esaurito e hai anche effettuato l’accesso a ChatGPT o Claude, sarà quest’ultimo a svolgere il lavoro fino al mese successivo. In cima alla dashboard appare un avviso, per esempio «Il credito dell’IA inclusa è esaurito fino al 1 gennaio. Fino ad allora, ChatGPT svolge il lavoro». Poi l’IA inclusa torna disponibile automaticamente. Una chiave API subentra solo se in precedenza gestiva il modello principale.

**Smetti di usare ChatGPT** disattiva questa opzione anche nei mesi successivi. Per riattivarla, vai in Impostazioni, **Modello**.

Se non hai una tua IA, o anche questa ha raggiunto il limite, il lavoro resta in attesa. In cima alla dashboard appare un avviso, per esempio «Limite di utilizzo dell’IA inclusa raggiunto. Si azzera il 1 gennaio». La notifica può comparire con uno o due minuti di ritardo.

ChatGPT non comunica alla tua Machine quando il tuo piano torna disponibile, quindi in questo caso la notifica non indica un orario. La tua richiesta resta attiva: l’attività mostra «La tua IA ha raggiunto il limite. Continuerò quando sarà di nuovo disponibile». La tua Machine ricontrolla ogni mezz’ora circa e riprende automaticamente.

Se termina il tuo accesso a ChatGPT o Claude, un’attività resta in attesa nello stesso modo e mostra, per esempio, «Hai effettuato la disconnessione da ChatGPT. Accedi di nuovo e continuerò». Le tue richieste non vengono eliminate.

## Con un modello di riserva

Se la tua Machine ha un modello di riserva associato a un altro piano o provider, subentra quando raggiungi un limite e il lavoro non resta in attesa. In cima alla dashboard appare «Limite di ChatGPT raggiunto, uso il modello di riserva». Se il modello di riserva smette di funzionare, il lavoro torna in pausa.

Se il servizio IA di un’attività è sovraccarico o smette temporaneamente di rispondere, l’attività continua con un modello di riserva funzionante che hai configurato, anche se ha già iniziato a usare gli strumenti. Se non è disponibile un modello di riserva funzionante, l’attività resta in attesa e riprova per un massimo di sei ore. Le nuove attività continuano a usare il modello abituale.

## Cambiare il modello principale

Il modello principale è quello che usa il resto di The Machine. Su una Machine ospitata, puoi cambiarlo nella pagina di configurazione, in La tua IA, oppure con **Cambia la tua IA** sotto il modello. Sul tuo computer, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) e la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
