---
title: Modello
area: settings
summary: Quale modello IA risponde per te, quanto ragiona e quanta parte dei limiti del tuo piano ha usato.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 5d858ea7e6019ec2
---
In **Impostazioni**, **Modello** mostra quali modelli IA svolgono le tue attività e come hai effettuato l’accesso, per esempio con ChatGPT. La riga di ogni modello indica a cosa serve: **Lettura e attività**, **Bozze** oppure **Lettura, attività e bozze** se un solo modello fa tutto.

Le IA con cui chatti, come Claude o ChatGPT collegati alla tua Machine, sono separate: aggiungerne, cambiarne o rimuoverne una non cambia nulla qui. Scopri di più in [Cambia o aggiungi un’IA](ai-connections.md#switch-or-add-an-ai).

## IA inclusa o il tuo modello

Se disponibile per il tuo account ospitato, **IA** ti permette di scegliere **Inclusa** o **Il tuo modello** e di cambiare scelta in qualsiasi momento. L’IA inclusa non richiede l’accesso e usa modelli più piccoli, adatti all’uso quotidiano: per le bozze usa GPT-6.1 Terra, per tutto il resto GPT-6 Luna. Il tuo modello usa i modelli più potenti del tuo piano. **IA** indica quale modello sta svolgendo le attività. Quando è attiva l’IA inclusa, una barra mostra quanta parte dell’utilizzo di questo mese hai consumato e quando si azzera.

La barra è piena quando il credito rimasto per il mese non basta per la prossima richiesta.

Con l’IA inclusa, vengono preparate in anticipo meno attività, con un ritmo che evita di esaurire il credito del mese.

**Il tuo modello** usa l’accesso a ChatGPT, Claude o un’altra IA. **Collega il tuo modello** apre la sezione La tua IA del tuo account, dove puoi accedere. Finché non colleghi un tuo modello, **IA** lo indica e l’IA inclusa continua a funzionare. Quando termina l’utilizzo incluso del mese e non hai ancora collegato una tua IA, viene mostrato anche **Collega il tuo modello**.

Se passi all’IA inclusa dopo aver raggiunto il limite del tuo piano, le attività possono riprendere subito: i limiti del tuo piano non si applicano all’IA inclusa.

Il tuo modello entra in funzione solo dopo aver risposto a un messaggio di prova. Se non risponde, l’IA inclusa continua a funzionare e **IA** spiega il motivo, per esempio «La tua IA non ha risposto in tempo» o «Hai raggiunto il limite di utilizzo della tua IA». **Riprova** invia un’altra richiesta al tuo modello.

Se una Machine ospitata non ha un’IA funzionante, per esempio perché l’accesso a ChatGPT o Claude non è stato completato, in cima ad **Attività** viene mostrato un avviso: **Accedi di nuovo** apre La tua IA, mentre **Usa l’IA inclusa** fa ripartire le attività con un solo tocco.

Su una Machine ospitata con accesso a ChatGPT, il modello principale è GPT-6.2 Sol: risponde più rapidamente di GPT-6.1 Sol allo stesso prezzo.

Se scade il tuo accesso a ChatGPT, viene mostrato **Serve il tuo intervento**. Se in precedenza hai usato l’IA inclusa su questa Machine, continuerà a svolgere le attività finché non effettui di nuovo l’accesso.

Durante l’orario di lavoro, la tua Machine ti avvisa una volta anche tramite notifica sul telefono, Telegram ed email, in base alle tue impostazioni. Se dopo tre giorni non hai ancora effettuato l’accesso, ricevi un’altra email con il numero di messaggi in attesa. **Accedi di nuovo** riavvia le attività in background. Lo stesso avviso viene mostrato anche per gli accessi ad altri modelli.

Se The Machine rinnova automaticamente il tuo accesso a ChatGPT, la riga mostra **Accesso mantenuto da The Machine**. Il rinnovo avviene in anticipo, in un momento tranquillo, mai mentre è in corso un’attività. Se la riga indica che il rinnovo non è attivo o continua a non riuscire, il tuo accesso funziona comunque e il team ne viene informato.

Su una Machine ospitata, l’accesso a Claude dura circa un anno. Con `claude auth login`, scade circa quattro settimane dopo l’accesso. Tre giorni prima viene mostrato **Serve il tuo intervento** e ricevi un’email. Quando l’accesso scade, ricevi una notifica e, se non è già stata inviata, anche quell’email. Le attività in background restano in attesa finché non accedi di nuovo. **Accedi di nuovo** risolve il problema con un solo passaggio e le attività ripartono subito.

Un piano personale ChatGPT o Claude può usare le tue chat per l’addestramento per impostazione predefinita: **Disattiva l’addestramento con i tuoi dati** apre l’impostazione sul sito del provider e **Fatto** nasconde la riga.

## Vai direttamente a ChatGPT

Con un piano ChatGPT, puoi accedere a The Machine stessa da **Impostazioni**, **Modello**. Le tue richieste vengono inviate direttamente a ChatGPT, così ricevi le risposte prima: risposte, domande in Cerca e Aiuto, modifiche a una bozza. Come prima, l’utilizzo viene conteggiato nel tuo piano ChatGPT. Disponibile solo con ChatGPT Go, Plus, Pro o Business.

Se la tua Machine usa già il tuo piano ChatGPT, in **Attività** potrebbe apparire una scheda che ti chiede di accedere di nuovo. Fino ad allora, tutto continua a funzionare come prima. **Più tardi** nasconde la scheda per una settimana, per alcune volte; il pulsante resta disponibile in **Impostazioni**, **Modello**.

Dopo l’accesso, la tua Machine passa automaticamente a ChatGPT. Se il tuo piano non include un modello che hai scelto o se la tua famiglia fa domande alla tua Machine, il funzionamento resta invariato e **Impostazioni**, **Modello** spiega il motivo.

Se ChatGPT termina l’accesso, la tua Machine torna a funzionare come prima e ti chiede di accedere di nuovo.

Con **Anche per il lavoro che svolge da sola** scegli se usare questo accesso anche per controlli, briefing e bozze.

Le tue domande e i messaggi necessari per rispondere vengono inviati a OpenAI. Se attivi l’opzione, viene inviato anche ciò che la Machine legge per preparare controlli, briefing e bozze. Le domande di chi fa parte della tua Fleet di famiglia non usano mai questo accesso.

L’accesso avviene sulla pagina di ChatGPT. Nell’app di The Machine, sul telefono o sul computer, e sul computer su cui gira la tua Machine, l’accesso viene ripristinato automaticamente. Se usi un altro browser, alla fine devi copiare un indirizzo: dopo aver confermato, viene mostrata una pagina che non si apre. Copiane l’indirizzo e incollalo in **Impostazioni**, **Modello**.

L’accesso viene conservato sul computer o sul server su cui gira la tua Machine, e in nessun altro luogo. Una volta effettuato l’accesso, puoi vedere che è attivo e uscire da qualsiasi dispositivo.

Per usare un piano ChatGPT Business serve prima modificare un’impostazione: un amministratore globale deve aprire [questa pagina](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) e impostare **Usa il piano ChatGPT** su **Consentito**. Fino ad allora, ChatGPT indica che l’organizzazione limita l’accesso. Non sei l’amministratore? **Copia una nota per loro** contiene il testo da inviare. Poi accedi di nuovo.

Dopo l’accesso, **Anche per il lavoro che svolge da sola** è una seconda opzione, disattivata finché non la attivi: serve per i controlli, i briefing e le bozze che prepara. Anche i messaggi necessari vengono inviati a OpenAI.

**Gestisci l’utilizzo** apre le impostazioni di ChatGPT, dove puoi vedere quanto hanno usato le tue app e impostare un limite per ciascuna. Quando viene mostrato **Limite di utilizzo raggiunto**, le risposte restano in attesa finché ChatGPT non ha di nuovo capacità.

**Esci** termina l’accesso lì e sul tuo computer. L’accesso a ChatGPT sugli altri dispositivi resta invariato.

## Modello e ragionamento per le chat

In **Chat**, scegli il modello e il livello di ragionamento per le chat delle tue attività e per Aiuto. Vengono mostrati solo i modelli e i livelli disponibili con il tuo accesso.

Quando esce una nuova versione di un modello già presente nell’elenco, la tua Machine può aggiungerla al selettore. Controlla ogni giorno e dopo un aggiornamento o un accesso. Il modello selezionato resta invariato e un modello che rimuovi non viene aggiunto di nuovo. L’IA inclusa mantiene i suoi modelli.

Un livello di ragionamento più alto migliora le risposte alle domande difficili, ma è più lento e consuma una parte maggiore del tuo piano. **Ragionamento ultra** usa assistenti per le domande più difficili e consuma più risorse. Una nuova Machine inizia con **Ragionamento basso**: offre buoni risultati consumando molto meno del tuo piano. Le modifiche si applicano dal messaggio successivo.

Per cambiare le impostazioni di una sola chat, tocca il modello o il livello di ragionamento sotto la casella del messaggio. Seleziona di nuovo l’opzione Impostazioni per usare le impostazioni generali.

I controlli, il tuo profilo e le bozze preparate in anticipo mantengono il proprio modello.

## Limiti

Se il tuo piano prevede limiti di utilizzo, come i limiti ogni 5 ore e settimanali di un piano ChatGPT o Claude, vengono mostrati il consumo e l’ora di azzeramento di ciascun limite. Consultare le informazioni non consuma il tuo piano.

## Spazio per le tue chat

Le attività in background lasciano spazio alle tue chat. Si mettono in pausa quando raggiungono circa il 65% del limite di 5 ore. I controlli dei nuovi messaggi proseguono fino a circa il 90% del limite settimanale; per le altre attività viene usato circa un settimo del limite settimanale al giorno. Gli accessi senza limiti, come una chiave API, non vengono mai messi in pausa.

Se il tuo modello principale è GPT Astra, le attività in background usano il modello Sol idoneo più recente dello stesso provider presente nell’elenco. Se non c’è un modello Sol nell’elenco, la tua Machine ne aggiunge uno quando trova un modello idoneo. Fino a quel momento, o se rimuovi l’unico modello Sol, le attività in background continuano a usare il modello principale. Astra non viene usato come modello di riserva per le attività in background. Le tue chat continuano a usare il modello scelto.

Con un accesso a ChatGPT e una versione di OpenClaw precedente a 2026.11.10, quando possibile le attività in background usano GPT-6.1 Sol al posto di GPT-6.2 Sol. In quella versione, GPT-6.2 Sol non riutilizza le istruzioni memorizzate nella cache e quindi consuma una parte maggiore del tuo piano.

Prima di un controllo, un modello più piccolo, GPT-6 Luna con ChatGPT o Haiku con Claude, mette da parte newsletter, promozioni e notifiche delle app che chiaramente non richiedono interventi, riducendo il consumo del tuo piano. Questi messaggi restano consultabili. I messaggi scritti da una persona, una fattura, un avviso di sicurezza o un codice di accesso vengono sempre controllati.

## Prima di raggiungere un limite

Se il tuo piano ChatGPT ha azzeramenti disponibili, in Attività viene mostrata una breve notifica quando le attività in background rallentano: intorno al 65% del limite di 5 ore o al 90% del limite settimanale. Indica quanto hai consumato e quanti azzeramenti restano. **Usa un azzeramento** riavvia i limiti dopo la tua conferma. × nasconde la notifica finché il limite non si azzera. Se non hai azzeramenti disponibili, non viene mostrato nulla.

Su una Machine ospitata, la tua Machine vede e usa gli azzeramenti dopo che hai effettuato l’accesso a Codex sulla tua Machine con lo stesso account ChatGPT. Fino ad allora, in Attività e Impostazioni viene mostrato **Attiva i ripristini**. Apre la sezione Codex della pagina di configurazione, dove accedi con un codice, come per l’accesso a ChatGPT.

## Quando si raggiunge un limite

In cima alla dashboard viene indicato quale limite è stato raggiunto e quando si azzera. Le attività restano in attesa e poi riprendono da dove si erano interrotte. Non perdi nulla. Se il tuo piano ChatGPT ha azzeramenti disponibili, **Usa un azzeramento** riavvia i limiti. Su una Machine ospitata senza accesso a Codex, **Attiva i ripristini** apre invece la pagina di configurazione. Altrimenti, **Vedi gli azzeramenti in ChatGPT** apre la pagina di ChatGPT.

Se raggiungi il limite prima del primo controllo, in Attività viene indicato e il primo controllo si avvia automaticamente quando il limite si azzera. Se un account con chiave API ha esaurito il credito, aggiungine tramite il provider: il primo controllo si avvia automaticamente entro pochi minuti. Se un provider continua a rifiutare una chiave API senza limiti di utilizzo consultabili, come una chiave Gemini gratuita, la chiave viene considerata soggetta a un limite: le attività restano in attesa mezz’ora tra un tentativo e l’altro.

I limiti delle chiavi gratuite sono troppo bassi per la tua Machine e aspettare non risolve il problema. Quando una chiave gratuita, o una chiave Gemini che non supera un breve test, raggiunge il limite, viene mostrato **Serve il tuo intervento** con il messaggio «La tua chiave IA continua a raggiungere i limiti, come succede con le chiavi gratuite». Usa una chiave con la fatturazione attiva. Su una Machine ospitata, **Scegli la tua IA** apre La tua IA e **Usa l’IA inclusa** permette di passare all’IA inclusa con un solo tocco.

Se la tua IA non risponde in tempo al breve test o è ancora in fase di avvio, in Attività viene mostrato «La tua IA non ha ancora risposto. Riproverà tra qualche minuto». Non devi fare nulla: il test viene eseguito di nuovo automaticamente.

Se il provider IA rifiuta la tua chiave API o la relativa fatturazione prima del primo controllo, per esempio perché la chiave è stata eliminata, il controllo resta in attesa. Viene mostrato **Serve il tuo intervento** con il messaggio «La tua chiave API ha smesso di funzionare. Controlla il credito, aggiungi una nuova chiave o usa un’altra IA».

Su una Machine ospitata, **Scegli la tua IA** apre La tua IA, dove puoi incollare una nuova chiave, mentre **Usa l’IA inclusa** permette di passare all’IA inclusa con un solo tocco. Quando la nuova chiave supera un breve test, il primo controllo si avvia automaticamente.

Per gli altri limiti, una Machine ospitata che offre l’IA inclusa chiede, quando viene raggiunto il limite: «Hai raggiunto il limite di ChatGPT. Vuoi continuare con l’IA inclusa fino all’azzeramento?» **Usa l’IA inclusa** permette alle attività di riprendere subito. In **IA** viene mostrato anche «Il tuo accesso funziona. Il limite si azzera alle 16:30». Non devi accedere di nuovo per un limite.

Dopo aver effettuato di nuovo l’accesso a ChatGPT o Claude, **IA** verifica che funzioni con una breve domanda. Mostra «Funziona» o spiega il problema. Dopo l’accesso a ChatGPT, la tua Machine deve prima riavviarsi, un’operazione che richiede circa un minuto.

Il tuo modello resta quello principale: l’IA inclusa lo sostituisce solo finché dura il limite e la dashboard mostra «Uso l’IA inclusa fino all’azzeramento del limite di ChatGPT alle 18:30». Dopo l’azzeramento, il tuo modello riprende automaticamente. Quando termina l’utilizzo incluso del mese, il limite torna a bloccare le attività come prima.

Quando esaurisci l’utilizzo mensile dell’IA inclusa e hai anche effettuato l’accesso a ChatGPT o Claude, sarà uno di questi a svolgere le attività fino al mese successivo. In cima alla dashboard viene mostrato un messaggio, per esempio «L’utilizzo dell’IA inclusa è esaurito fino al 1 gennaio. Fino ad allora, le attività vengono svolte da ChatGPT». L’IA inclusa torna poi disponibile automaticamente. Una chiave API subentra solo se era già usata per il modello principale.

**Smetti di usare ChatGPT** interrompe questa modalità, anche nei mesi successivi. Puoi riattivarla in Impostazioni, **Modello**.

Se non hai una tua IA o anche la tua ha raggiunto il limite, le attività restano in attesa. In cima alla dashboard viene mostrato un messaggio, per esempio «Limite di utilizzo dell’IA inclusa raggiunto. Si azzera il 1 gennaio».

## Con un modello di riserva

Se la tua Machine ha un modello di riserva con un altro piano o provider, subentra quando viene raggiunto un limite e le attività non restano in attesa. In cima alla dashboard viene mostrato «Limite di ChatGPT raggiunto, uso il modello di riserva». Se il modello di riserva smette di funzionare, le pause riprendono.

Se il servizio IA di un’attività è sovraccarico o smette brevemente di rispondere, l’attività prosegue con un modello di riserva funzionante che hai configurato, anche se ha già iniziato a usare strumenti. Se non è disponibile un modello di riserva funzionante, l’attività resta in attesa e riprova per un massimo di sei ore. Le nuove attività continuano ad avviarsi con il modello che usi di solito.

## Cambiare il modello principale

Il modello principale è quello usato dal resto di The Machine. Su una Machine ospitata, puoi cambiarlo nella pagina di configurazione, in La tua IA, oppure con **Cambia la tua IA** sotto il modello. Sul tuo computer, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) e la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
