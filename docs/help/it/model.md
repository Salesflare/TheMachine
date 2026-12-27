---
title: Modello
area: settings
summary: Quale modello di IA risponde per te, quanto ragiona e quanta parte dei limiti del tuo piano ha usato.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 46f7ee2cb87c6b50
---
In **Impostazioni** > **Modello** vedi quali modelli di IA svolgono il tuo lavoro e come hai effettuato l’accesso, per esempio con ChatGPT. La descrizione di ogni modello indica a cosa serve: **Lettura e attività**, **Bozze** oppure **Lettura, attività e bozze** se un solo modello fa tutto.

Le IA con cui chatti, come Claude o ChatGPT collegati alla tua Machine, sono separate: aggiungerne una, cambiarla o rimuoverla non modifica nulla qui. Vedi [Cambia o aggiungi un’IA](ai-connections.md#switch-or-add-an-ai).

## IA inclusa o il tuo modello

Se il tuo account ospitato lo prevede, **IA** ti permette di scegliere **Inclusa** o **Il tuo modello** e di cambiare scelta quando vuoi. L’IA inclusa non richiede l’accesso e usa modelli più piccoli, adatti all’uso quotidiano: le bozze usano GPT-6.1 Terra, tutto il resto GPT-6 Luna. Il tuo modello usa i modelli più potenti del tuo piano. **IA** indica quale modello sta svolgendo il lavoro. Quando è attiva l’IA inclusa, una barra mostra quanta parte del consumo mensile hai usato e quando si azzera.

La barra risulta piena quando il consumo che resta per il mese non basta per la prossima richiesta.

Con l’IA inclusa vengono preparate in anticipo meno attività, a un ritmo che evita di esaurire il consumo mensile.

**Il tuo modello** usa l’accesso al tuo account ChatGPT, Claude o un’altra IA. **Collega il tuo modello** apre la sezione La tua IA del tuo account, dove puoi accedere. Finché non colleghi un modello tuo, **IA** lo indica e l’IA inclusa continua a funzionare. Quando hai esaurito il consumo mensile incluso e non hai ancora un’IA tua, compare anche **Collega il tuo modello**.

Passare all’IA inclusa dopo aver raggiunto il limite del tuo piano ti permette di continuare subito a lavorare: i limiti del tuo piano non si applicano all’IA inclusa.

Il tuo modello entra in funzione solo dopo aver risposto a un messaggio di prova. Se non risponde, l’IA inclusa continua a funzionare e **IA** spiega il motivo, per esempio «La tua IA non ha risposto in tempo» oppure «Hai raggiunto il limite di utilizzo della tua IA». **Riprova** prova a usare di nuovo il tuo modello.

Se una Machine ospitata non ha un’IA funzionante, per esempio perché non hai completato l’accesso a ChatGPT o Claude, in cima ad **Attività** compare un avviso: **Accedi di nuovo** ti fa accedere da lì, mentre **Usa l’IA inclusa** riavvia il lavoro con un solo tocco.

Su una Machine ospitata con accesso a ChatGPT, il modello principale è GPT-6.2 Sol: risponde più velocemente di GPT-6.1 Sol allo stesso prezzo.

Se il tuo accesso a ChatGPT termina, te lo indica **Serve il tuo intervento**. Se in precedenza hai usato l’IA inclusa su questa Machine, sarà quella a svolgere il lavoro finché non accedi di nuovo.

Durante l’orario di lavoro, la tua Machine ti avvisa una volta anche con una notifica sul telefono, Telegram ed email, in base alle tue impostazioni. Se dopo tre giorni non hai ancora effettuato l’accesso, riceverai un’altra email con il numero di messaggi in attesa. **Accedi di nuovo** apre la dashboard, pronta per l’accesso, e riavvia il lavoro in background. Lo stesso avviso vale per gli accessi agli altri modelli.

Quando The Machine rinnova automaticamente il tuo accesso a ChatGPT, la descrizione indica **Accesso mantenuto da The Machine**. Il rinnovo avviene in anticipo, in un momento tranquillo, mai mentre è in corso un’attività. Se la descrizione indica che il rinnovo non è attivo o continua a non riuscire, il tuo accesso funziona comunque e il team ne viene informato.

Su una Machine ospitata, l’accesso a Claude dura circa un anno. Con `claude auth login`, termina circa quattro settimane dopo l’accesso. Tre giorni prima, **Serve il tuo intervento** te lo segnala e ricevi un’email. Una volta terminato, ricevi una notifica e, se non era già stata inviata, anche quell’email. Il lavoro in background resta in pausa finché non accedi di nuovo.

**Accedi di nuovo** ti guida un passaggio alla volta: tocca **Apri Claude**, poi incolla il codice che appare. La tua Machine pone a Claude una breve domanda e ti dice se funziona. Se interrompi la procedura a metà o il codice viene rifiutato, l’accesso precedente resta invariato.

Un piano personale ChatGPT o Claude potrebbe usare per impostazione predefinita le tue chat per l’addestramento: **Disattiva l’addestramento con i tuoi dati** apre questa impostazione sul sito del provider e **Fatto** nasconde la descrizione.

## Vai direttamente a ChatGPT

Con un piano ChatGPT puoi accedere a ChatGPT per The Machine stessa, da **Impostazioni** > **Modello**. Le tue richieste vengono inviate direttamente a ChatGPT, così ricevi prima le risposte: risposte in chat, domande in Cerca e Aiuto e modifiche a una bozza. Il consumo viene conteggiato nel tuo piano ChatGPT, come prima. La funzione è disponibile solo con ChatGPT Go, Plus, Pro o Business, non con un piano gratuito.

Se la tua Machine usa già il tuo piano ChatGPT, una scheda in **Attività** potrebbe chiederti di accedere ancora una volta. Fino ad allora, tutto continua a funzionare come adesso. **Più tardi** nasconde la scheda per una settimana, per alcune volte; il pulsante resta in **Impostazioni** > **Modello**.

Dopo l’accesso, la tua Machine passa automaticamente a ChatGPT. Se il tuo piano non include un modello che hai scelto, oppure se qualcuno della tua famiglia fa domande alla tua Machine, tutto resta com’è e **Impostazioni** > **Modello** ne spiega il motivo.

Se ChatGPT termina l’accesso, la tua Machine torna a funzionare come prima e ti chiede di accedere di nuovo.

In **Anche per il lavoro che svolge da sola** puoi scegliere se usare questo accesso anche per controlli, riepiloghi e bozze.

La tua domanda e i messaggi necessari per rispondere vengono inviati a OpenAI, insieme ai contenuti che legge per controlli, riepiloghi e bozze, se hai attivato l’opzione. Le domande di chi fa parte della tua famiglia non usano mai questo accesso.

L’accesso avviene sulla pagina di ChatGPT. Nell’app di The Machine, sul telefono o sul computer, e sul computer su cui è attiva la tua Machine, torni alla sessione già autenticata in automatico. Se usi un altro browser, alla fine devi copiare un indirizzo: dopo aver confermato, si apre una pagina che non si carica. Copia il suo indirizzo e incollalo nella finestra in attesa. Se l’hai chiusa, **Mostra**, in **Impostazioni** > **Modello**, la riapre.

L’accesso viene salvato solo sul computer o sul server su cui è attiva la tua Machine. Una volta effettuato l’accesso, puoi vederlo e uscire da qualsiasi dispositivo.

Per usare un piano ChatGPT Business serve prima modificare un’impostazione: un amministratore globale apre [questa pagina](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) e imposta **Usa piano ChatGPT** su **Consentito**. Finché non lo fa, ChatGPT segnala che l’organizzazione limita l’accesso. Non sei l’amministratore? **Copia una nota per loro** contiene il testo da inviare. Poi accedi di nuovo.

Dopo l’accesso, **Anche per il lavoro che svolge da sola** è una seconda opzione, disattivata finché non la attivi: riguarda controlli, riepiloghi e bozze preparati dalla tua Machine. Anche i messaggi necessari per queste attività vengono inviati a OpenAI.

**Gestisci l’utilizzo** apre le impostazioni di ChatGPT, dove puoi vedere quanto hanno usato le tue app e impostare un limite per ciascuna. Quando compare **Limite di utilizzo raggiunto**, le risposte restano in attesa finché ChatGPT non è di nuovo disponibile.

**Esci** termina la sessione qui e sul tuo computer. L’altro accesso a ChatGPT resta invariato.

## Modello e ragionamento nelle chat

In **Chat** scegli il modello e il livello di ragionamento per le chat delle tue attività e per Aiuto. Vedi solo i modelli e i livelli disponibili con il tuo accesso.

Quando esce una versione più recente di un modello già presente nell’elenco, la tua Machine può aggiungerla al selettore. Controlla ogni giorno e dopo un aggiornamento o un accesso. Il modello che stai usando resta selezionato e un modello che rimuovi non viene aggiunto di nuovo. L’IA inclusa mantiene i propri modelli.

Più ragionamento aiuta a rispondere meglio alle domande difficili, ma è più lento e consuma di più il tuo piano. **Ragionamento ultra** coinvolge altri modelli per le domande più difficili e consuma più di tutti. Una nuova Machine parte da **Ragionamento basso**: offre buoni risultati consumando molto meno del tuo piano. Le modifiche si applicano dal messaggio successivo.

Per cambiare impostazione solo per una chat, tocca il modello o il livello di ragionamento sotto il campo del messaggio. Seleziona di nuovo l’opzione delle Impostazioni per seguire le impostazioni generali.

I controlli, il tuo profilo e le bozze preparate in anticipo usano ciascuno un proprio modello.

## Limiti

Se il tuo piano prevede limiti di utilizzo, come i limiti di cinque ore e settimanali dei piani ChatGPT o Claude, vedi quanto hai usato e quando si azzera ciascun limite. Consultare questa pagina non consuma il tuo piano.

## Spazio per le tue chat

Il lavoro in background lascia spazio alle tue chat. Si mette in pausa quando raggiungi circa il 65% del limite di cinque ore. I controlli dei nuovi messaggi continuano fino a circa il 90% del limite settimanale; le altre attività usano circa un settimo del limite settimanale al giorno. Un accesso senza limiti, come una chiave API, non viene mai messo in pausa.

Se GPT Astra è il tuo modello principale, il lavoro in background usa il modello Sol idoneo più recente nel tuo elenco, dello stesso provider. Se nell’elenco non c’è un modello Sol, la tua Machine ne aggiunge uno quando ne trova uno idoneo. Fino ad allora, o se rimuovi l’unico Sol, il lavoro in background continua a usare il tuo modello principale. Astra non viene usato come alternativa per il lavoro in background. Le tue chat continuano a usare il modello che hai scelto.

Con un accesso a ChatGPT e una versione di OpenClaw precedente a 2026.11.10, il lavoro in background usa GPT-6.1 Sol al posto di GPT-6.2 Sol, se consentito. In quella versione, GPT-6.2 Sol non riutilizza le istruzioni salvate nella cache e quindi consuma di più il tuo piano.

Prima di un controllo, un modello leggero (GPT-6 Luna con ChatGPT, Haiku con Claude) mette da parte newsletter, promozioni e notifiche delle app che chiaramente non richiedono interventi. In questo modo i controlli consumano meno del tuo piano. I messaggi restano consultabili. I messaggi scritti da una persona, le fatture, gli avvisi di sicurezza e i codici di accesso vengono sempre controllati.

## Prima di raggiungere un limite

Se il tuo piano ChatGPT ha degli azzeramenti disponibili, in Attività compare una breve notifica quando il lavoro in background rallenta: intorno al 65% del limite di cinque ore o al 90% del limite settimanale. Indica quanto hai usato e quanti azzeramenti restano. **Usa un azzeramento** riavvia i limiti dopo la tua conferma. × nasconde la notifica fino al ripristino del limite. Se non hai azzeramenti disponibili, non compare nulla.

Su una Machine ospitata, la tua Machine rileva e usa gli azzeramenti una volta effettuato l’accesso a Codex sulla tua Machine con lo stesso account ChatGPT. Fino ad allora, in Attività e nelle Impostazioni compare **Attiva i ripristini**. Ti fa accedere a Codex con un codice, come per l’accesso a ChatGPT.

## Quando raggiungi un limite

In cima alla dashboard è indicato quale limite hai raggiunto e quando si azzera. Il lavoro resta in attesa, poi riprende da dove si era interrotto. Non perdi nulla. Se il tuo piano ChatGPT include azzeramenti, **Usa un azzeramento** riavvia i limiti. Su una Machine ospitata senza accesso a Codex, **Attiva i ripristini** ti fa prima accedere a Codex. Altrimenti **Vedi gli azzeramenti in ChatGPT** apre la pagina di ChatGPT.

Se raggiungi un limite prima del primo controllo, in Attività compare un avviso e il primo controllo parte automaticamente quando il limite si azzera. Se l’account associato a una chiave API ha esaurito i crediti, aggiungine tramite il provider: il primo controllo partirà automaticamente entro pochi minuti. Una chiave API senza limiti di utilizzo consultabili, come una chiave Gemini gratuita, viene considerata soggetta a limiti quando il provider continua a rifiutarla: in questo caso, il lavoro resta in attesa per mezz’ora tra un tentativo e l’altro.

I limiti delle chiavi gratuite sono troppo bassi per la tua Machine e aspettare non risolve il problema. Se una chiave gratuita, o una chiave Gemini che non riesce a superare un breve test, raggiunge il limite, **Serve il tuo intervento** indica: «La tua chiave IA continua a raggiungere i propri limiti, come succede con le chiavi gratuite». Usa una chiave con la fatturazione attiva. Su una Machine ospitata, **Scegli la tua IA** apre La tua IA e **Usa l’IA inclusa** permette di passare all’IA inclusa con un solo tocco.

Se la tua IA non risponde in tempo al breve test o è ancora in fase di avvio, in Attività compare: «La tua IA non ha ancora risposto. Nuovo tentativo tra qualche minuto». Non devi fare nulla: il test viene ripetuto automaticamente.

Se il provider della tua IA rifiuta la chiave API o la fatturazione prima del primo controllo, per esempio perché la chiave è stata eliminata, il controllo resta in attesa. **Serve il tuo intervento** indica: «La tua chiave API ha smesso di funzionare. Controlla i crediti, aggiungi una nuova chiave o usa un’altra IA».

Su una Machine ospitata, **Scegli la tua IA** apre La tua IA, dove puoi incollare una nuova chiave, mentre **Usa l’IA inclusa** permette di passare all’IA inclusa con un solo tocco. Quando la nuova chiave supera un breve test, il primo controllo parte automaticamente.

Per gli altri limiti, quando vengono raggiunti una Machine ospitata che offre l’IA inclusa ti chiede: «Hai raggiunto il limite di ChatGPT. Vuoi continuare con l’IA inclusa fino all’azzeramento?» **Usa l’IA inclusa** ti permette di continuare subito il lavoro. In **IA** compare anche: «Il tuo accesso funziona. Il limite si azzera alle 16:30». Non devi accedere di nuovo per un limite.

Dopo aver effettuato di nuovo l’accesso a ChatGPT o Claude, **IA** lo verifica con una breve domanda. Indica «Funziona» oppure spiega qual è il problema. Dopo l’accesso a ChatGPT, la tua Machine si riavvia, operazione che richiede circa un minuto.

Il tuo modello resta quello principale: l’IA inclusa lo sostituisce solo finché dura il limite e nella dashboard compare, per esempio, «Uso l’IA inclusa fino all’azzeramento del limite di ChatGPT alle 18:30». Dopo l’azzeramento, il tuo modello riprende automaticamente il suo posto. Quando esaurisci il consumo mensile incluso, il limite torna a bloccare il lavoro come prima.

Quando esaurisci il consumo mensile dell’IA inclusa e hai anche effettuato l’accesso a ChatGPT o Claude, sarà quel modello a svolgere il lavoro fino al mese successivo. In cima alla dashboard compare un avviso, per esempio: «Hai esaurito il consumo dell’IA inclusa fino al 1 gen. Fino ad allora, ChatGPT svolgerà il lavoro». Poi l’IA inclusa torna disponibile automaticamente. Una chiave API subentra solo se era già usata per il modello principale.

**Smetti di usare ChatGPT** disattiva questa opzione anche per i mesi successivi. Puoi riattivarla in **Impostazioni** > **Modello**.

Se non hai una tua IA o anche quella ha raggiunto il limite, il lavoro resta in attesa. In cima alla dashboard compare un avviso, per esempio: «Hai raggiunto il limite di utilizzo dell’IA inclusa. Si azzera il 1 gen». La notifica può comparire con uno o due minuti di ritardo.

## Con un modello alternativo

Se la tua Machine ha un modello alternativo su un altro piano o provider, lo usa quando raggiungi un limite e il lavoro non resta in attesa. In cima alla dashboard compare: «Hai raggiunto il limite di ChatGPT, uso il modello alternativo». Se anche il modello alternativo smette di funzionare, il lavoro torna a fermarsi.

Se il servizio IA di un’attività è sovraccarico o smette brevemente di rispondere, l’attività continua con un modello alternativo funzionante che hai configurato, anche se ha già iniziato a usare strumenti. Se non c’è un modello alternativo funzionante, resta in attesa e riprova per un massimo di sei ore. Le nuove attività continuano a partire con il modello che usi di solito.

## Cambia il modello principale

Il modello principale è quello che usa il resto di The Machine. Su una Machine ospitata, cambialo nella pagina di configurazione, in La tua IA, oppure selezionando **Cambia la tua IA** sotto il modello. Sul tuo computer, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) e la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
