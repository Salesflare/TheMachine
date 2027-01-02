---
title: Modello
area: settings
summary: Quale modello di IA ti risponde, quanto ragiona e quanto ha consumato dei limiti del tuo piano.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: c357b2e294980c62
---
In **Impostazioni**, **Modello** vedi quali modelli di IA svolgono il tuo lavoro e come hai effettuato l’accesso, per esempio con ChatGPT. La riga di ogni modello indica a cosa serve: **Lettura e attività**, **Bozze** oppure **Lettura, attività e bozze** se un modello fa tutto. Se il tuo piano ChatGPT o Claude non include il modello scelto, il lavoro viene svolto dal modello successivo più piccolo incluso nel piano. La riga indica quale.

Claude Opus 5.6 richiede ad Anthropic di conservare i tuoi dati per [almeno 30 giorni](https://support.claude.com/en/articles/15425695). Se la tua organizzazione non lo consente, il lavoro viene svolto da Claude Opus 5.5.

Le IA con cui chatti, come Claude o ChatGPT collegati alla tua Machine, sono separate: aggiungerne una, cambiarla o rimuoverla non cambia nulla qui. Vedi [Cambia o aggiungi un’IA](ai-connections.md#switch-or-add-an-ai).

## Scegli la tua IA

Su una Machine ospitata, scegli la tua IA in un’unica finestra. **Scegli la tua IA**, **Cambia la tua IA** e **Collega il tuo modello** aprono tutte questa finestra.

- **IA inclusa**: modelli più piccoli, senza bisogno di accedere. Premi **Usalo**.
- **ChatGPT** o **Claude**: premi **Accedi** e segui i passaggi. Hai già effettuato l’accesso? Premi **Usalo**.
- **Usa una chiave API**: scegli il servizio, incolla la chiave e premi **Collega**.

Prima, la tua Machine pone una breve domanda alla nuova IA. L’IA che usi ora continua a funzionare finché la nuova non risponde. Se non risponde, non cambia nulla e la finestra ti spiega il motivo. Nel frattempo puoi chiuderla: la modifica prosegue da sola.

## IA inclusa o il tuo modello

Se il tuo account ospitato la supporta, **IA** ti permette di scegliere **Inclusa** o **La tua IA** e di passare da una all’altra quando vuoi. Per usare l’IA inclusa non serve accedere e vengono usati modelli più piccoli, adatti all’uso quotidiano: per le bozze usa GPT-6.1 Terra, per tutto il resto GPT-6 Luna. Il tuo modello usa quelli più potenti inclusi nel tuo piano. **IA** indica quale modello sta svolgendo il lavoro. Quando è attiva l’IA inclusa, una barra mostra quanto hai usato questo mese e quando si azzera.

La barra è piena quando quello che resta del mese non basta per la richiesta successiva.

Con l’IA inclusa vengono preparate in anticipo meno attività, a un ritmo che evita di esaurire il limite mensile.

**La tua IA** usa l’accesso al tuo account ChatGPT, Claude o a un’altra IA. **Collega il tuo modello** ti permette di accedere direttamente da lì o di incollare una chiave API. Finché non colleghi un’IA tua, **IA** te lo segnala e l’IA inclusa continua a funzionare. Quando esaurisci l’utilizzo mensile dell’IA inclusa e non hai ancora una tua IA, compare anche **Collega il tuo modello**.

Se passi all’IA inclusa dopo aver raggiunto il limite del tuo piano, il lavoro riprende subito: i limiti del tuo piano non valgono per l’IA inclusa.

Il tuo modello subentra solo dopo aver risposto a un messaggio di prova. Se non risponde, l’IA inclusa continua a funzionare e **IA** indica il motivo, per esempio «La tua IA non ha risposto in tempo» o «Hai raggiunto il limite di utilizzo della tua IA». **Riprova** prova di nuovo a usare il tuo modello.

Se una Machine ospitata non ha un’IA funzionante, per esempio perché l’accesso a ChatGPT o Claude non è stato completato, in cima ad **Attività** compare un avviso: **Accedi di nuovo** ti permette di accedere direttamente da lì e **Usa l’IA inclusa** fa ripartire il lavoro con un solo tocco.

Su una Machine ospitata con accesso a ChatGPT, il modello principale è GPT-6.2 Sol: risponde più velocemente di GPT-6.1 Sol allo stesso prezzo.

Se la tua sessione ChatGPT scade, compare **Serve il tuo intervento**. Se avevi già usato l’IA inclusa su questa Machine, sarà lei a svolgere il lavoro finché non accedi di nuovo.

Durante l’orario di lavoro, la tua Machine ti avvisa una volta con una notifica sul telefono, su Telegram e via email, in base alle tue impostazioni. Se dopo tre giorni hai ancora effettuato la disconnessione, ricevi un’altra email con il numero di messaggi in attesa. **Accedi di nuovo** apre il pannello con l’accesso già pronto e riavvia il lavoro in background. Lo stesso avviso vale per gli accessi agli altri modelli.

Se The Machine rinnova automaticamente il tuo accesso a ChatGPT, la riga indica **Accesso mantenuto da The Machine**. Il rinnovo avviene in anticipo, in un momento tranquillo, mai mentre è in corso un’attività. Se la riga indica che il rinnovo non è attivo o continua a non riuscire, il tuo accesso continua a funzionare e il team ne viene informato.

Su una Machine ospitata, l’accesso a Claude dura circa un anno. Con `claude auth login`, scade circa quattro settimane dopo l’accesso. Tre giorni prima della scadenza compare **Serve il tuo intervento** e ricevi un’email. Quando l’accesso scade, ricevi una notifica e, se non l’hai già ricevuta, anche un’email. Finché non accedi di nuovo, il lavoro in background resta in attesa.

**Accedi di nuovo** ti guida un passaggio alla volta: prima **Apri Claude**, poi incolla il codice che compare. La tua Machine pone a Claude una breve domanda e ti dice se funziona. Se ti fermi a metà o il codice viene rifiutato, l’accesso precedente resta com’era.

Un piano personale ChatGPT o Claude può usare le tue chat per l’addestramento per impostazione predefinita: **Disattiva l’addestramento con i tuoi dati** apre questa impostazione sul sito del provider, mentre **Fatto** nasconde la riga.

## Quando OpenClaw svolge parte del lavoro

La funzione è in prova su alcune Machine gestite in proprio, quindi sulla tua potrebbe non essere ancora disponibile. Con OpenClaw attivo, la tua Machine svolge il proprio lavoro e OpenClaw la aiuta. Se un tipo di lavoro, come le routine o la lettura dei nuovi messaggi, non riesce per due volte di seguito, OpenClaw se ne occupa per un giorno. In **Impostazioni**, **Modello** trovi indicato quale lavoro svolge e quando la tua Machine riproverà da sola: dopo un giorno o al prossimo aggiornamento.

Un limite di utilizzo, un accesso scaduto, l’assenza di Internet o il tuo **Ferma** non sono considerati errori. Se hai attivato o disattivato `own_loop` in `config.json`, l’impostazione resta quella che hai scelto. Vedi [Lavorare senza OpenClaw](without-openclaw.md).

## Direttamente a ChatGPT

Con un piano ChatGPT puoi accedere a ChatGPT per The Machine da **Impostazioni**, **Modello**. Le tue richieste vengono inviate direttamente a ChatGPT, così ricevi le risposte prima: risposte, domande in Cerca e Aiuto, modifiche a una bozza. Come prima, il loro utilizzo viene conteggiato nel tuo piano ChatGPT. La funzione è disponibile solo con ChatGPT Go, Plus, Pro o Business, non con un piano gratuito.

Se la tua Machine usa già il tuo piano ChatGPT, in **Attività** può comparire una scheda che ti chiede di accedere di nuovo. Fino a quel momento, tutto continua a funzionare come adesso. **Più tardi** nasconde la scheda per una settimana, per alcune volte. Il pulsante resta in **Impostazioni**, **Modello**.

Dopo l’accesso, la tua Machine passa automaticamente al nuovo metodo. Se il tuo piano non include un modello che hai scelto o se qualcuno della tua famiglia fa domande alla tua Machine, tutto resta com’era e **Impostazioni**, **Modello** spiega il motivo.

Se ChatGPT termina la sessione, la tua Machine torna a funzionare come prima e ti chiede di accedere di nuovo.

La tua domanda e i messaggi necessari per rispondere vengono inviati a OpenAI. Quando è attiva l’opzione **Anche per il lavoro che svolge da sola**, vengono inviati anche i contenuti che la tua Machine legge per revisioni, brief e bozze. Le domande di una persona della tua famiglia non usano mai questo accesso.

L’accesso avviene sulla pagina di ChatGPT. Nell’app di The Machine, sul telefono o sul computer, e sul computer su cui gira la tua Machine, l’accesso viene ripristinato automaticamente.

In un altro browser, premi **Apri nell’app di The Machine** e accedi da lì. Se non hai l’app, accedi direttamente da quel browser: dopo aver dato conferma, compare una pagina che non si apre. Copia l’indirizzo e incollalo nella finestra in attesa, entro 30 minuti. Se aspetti più a lungo, accedi di nuovo per ricevere un nuovo link. Se l’app non si apre, la finestra mostra da sola questi passaggi.

Hai chiuso la finestra? **Mostra**, sotto **Impostazioni**, **Modello**, la riapre.

L’accesso viene conservato solo sul computer o sul server su cui gira la tua Machine, in nessun altro posto. Una volta effettuato l’accesso, puoi vederlo e uscire da qualsiasi dispositivo.

Per un piano ChatGPT Business serve prima un’impostazione: un amministratore globale apre [questa pagina](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) e imposta **Use ChatGPT plan** su **Allowed**. Fino a quel momento, ChatGPT indica che l’organizzazione limita l’accesso. Non sei l’amministratore? **Copia una nota per loro** ti dà il testo da inviare. Poi accedi di nuovo.

Dopo aver effettuato l’accesso, **Anche per il lavoro che svolge da sola** è una seconda opzione, disattivata finché non la attivi: riguarda revisioni, brief e bozze preparati dalla tua Machine. Anche i messaggi necessari per questo lavoro vengono inviati a OpenAI.

**Gestisci l’utilizzo** apre le impostazioni di ChatGPT, dove puoi vedere quanto hanno usato le tue app e impostare un limite per ciascuna. Quando compare **Limite di utilizzo raggiunto**, le risposte restano in attesa finché ChatGPT non è di nuovo disponibile.

**Esci** termina la sessione lì e sul tuo computer. Gli altri accessi a ChatGPT restano invariati.

## Modello e ragionamento per le chat

In **Chat**, scegli il modello e il livello di ragionamento per le chat delle tue attività e per Aiuto. Vedrai solo i modelli e i livelli disponibili con il tuo accesso.

Quando esce una versione più recente di un modello già presente nell’elenco, la tua Machine può aggiungerla al selettore. Controlla ogni giorno e dopo un aggiornamento o un nuovo accesso. Il modello attualmente selezionato resta selezionato e un modello che rimuovi resta rimosso. L’IA inclusa mantiene i propri modelli.

Più ragionamento migliora le risposte alle domande difficili, ma richiede più tempo e consuma di più il tuo piano. **Ragionamento ultra** usa assistenti per le domande più difficili e consuma più di tutti gli altri livelli. Una nuova Machine parte da **Ragionamento basso**: offre buoni risultati consumando molto meno del tuo piano. La modifica si applica dal messaggio successivo.

Per cambiarlo solo in una chat, tocca il modello o il livello di ragionamento sotto la casella del messaggio. Seleziona di nuovo l’opzione delle Impostazioni per seguire le impostazioni.

I controlli, il tuo profilo e le bozze preparate in anticipo mantengono il proprio modello.

## Limiti

Se il tuo piano prevede limiti di utilizzo, come quelli di 5 ore e settimanali dei piani ChatGPT o Claude, vedrai quanto ne hai usato e quando si azzera ciascun limite. Consultare questa schermata non consuma il tuo piano.

## Spazio per le tue chat

Il lavoro in background lascia spazio alle tue chat. Si mette in pausa intorno al 65% del limite di 5 ore. I controlli dei nuovi messaggi continuano fino a circa il 90% del limite settimanale; il resto del lavoro usa circa un settimo del limite settimanale al giorno. Un accesso senza limiti di utilizzo, come una chiave API, non viene mai messo in pausa.

Se GPT Astra è il tuo modello principale, il lavoro in background usa il modello Sol idoneo più recente dello stesso provider presente nell’elenco. Se l’elenco non contiene un modello Sol, la tua Machine ne aggiunge uno quando ne trova uno idoneo. Fino a quel momento, o se rimuovi l’unico modello Sol, il lavoro in background continua a usare il modello principale. Astra non viene usato come modello di riserva per il lavoro in background. Le tue chat continuano a usare il modello che hai scelto.

Con un accesso a ChatGPT e una versione di OpenClaw precedente a 2026.11.10, il lavoro in background usa GPT-6.1 Sol al posto di GPT-6.2 Sol, se disponibile. In quella versione, GPT-6.2 Sol non riutilizza le istruzioni memorizzate nella cache e quindi consuma di più il tuo piano.

Prima di un controllo, un modello più piccolo, GPT-6 Luna con ChatGPT o Haiku con Claude, mette da parte newsletter, promozioni e avvisi delle app che chiaramente non richiedono attenzione, così i controlli consumano meno del tuo piano. Restano comunque consultabili. I messaggi scritti da una persona, le bollette, gli avvisi di sicurezza e i codici di accesso vengono sempre controllati.

## Prima di raggiungere un limite

Se il tuo piano ChatGPT ha azzeramenti disponibili, in Attività compare una breve riga quando il lavoro in background rallenta: intorno al 65% del limite di 5 ore o al 90% di quello settimanale. La riga indica quanto hai usato e quanti azzeramenti restano. **Usa un azzeramento** azzera i limiti dopo la tua conferma. × nasconde la riga finché il limite non si azzera. Se non hai azzeramenti disponibili, non compare nulla.

Su una Machine ospitata, la tua Machine vede e usa gli azzeramenti quando hai effettuato l’accesso a Codex sulla tua Machine con lo stesso account ChatGPT. Fino a quel momento, in Attività e Impostazioni compare **Attiva gli azzeramenti**. Accedi a Codex con un codice, come per l’accesso a ChatGPT.

## Quando viene raggiunto un limite

In cima al pannello viene indicato quale limite è stato raggiunto e quando si azzera. Il lavoro resta in attesa e poi riprende da dove si era interrotto. Non perdi nulla. Se il tuo piano ChatGPT ha degli azzeramenti, **Usa un azzeramento** azzera i limiti. Su una Machine ospitata senza accesso a Codex, **Attiva gli azzeramenti** ti fa accedere prima a Codex. Altrimenti, **Vedi gli azzeramenti in ChatGPT** apre la pagina di ChatGPT.

Se il limite viene raggiunto prima che tu dia un’occhiata, in Attività compare un avviso e il primo controllo parte da solo quando il limite si azzera. Se un account associato a una chiave API ha esaurito i crediti, ricarica il tuo account con il provider: il primo controllo partirà da solo entro pochi minuti. Una chiave API senza limiti di utilizzo consultabili, per esempio una chiave Gemini gratuita, viene considerata limitata se il provider continua a rifiutarla. In quel caso, il lavoro resta in attesa per mezz’ora tra un tentativo e l’altro.

I limiti delle chiavi gratuite sono troppo bassi per la tua Machine, e aspettare non risolve il problema. Quando una chiave gratuita, o una chiave Gemini che non supera una breve prova, raggiunge il limite, **Serve il tuo intervento** indica: «La tua chiave IA raggiunge continuamente i limiti, come succede con le chiavi gratuite». Usa una chiave con la fatturazione attiva. Su una Machine ospitata, **Scegli la tua IA** ti permette di sceglierne un’altra, mentre **Usa l’IA inclusa** ti consente di passare subito all’IA inclusa.

Se la tua IA non risponde in tempo al breve test o è ancora in fase di avvio, in Attività compare «La tua IA non ha ancora risposto. Riproverà tra qualche minuto». Non devi fare nulla: il test si ripete automaticamente.

Se il provider della tua IA rifiuta la tua chiave API o la relativa fatturazione prima del primo controllo, per esempio perché la chiave è stata eliminata, il primo controllo resta in attesa. **Serve il tuo intervento** mostra «La tua chiave API ha smesso di funzionare. Controlla i crediti, aggiungi una nuova chiave o usa un’altra IA».

Se la tua chiave funziona ma non può usare il modello principale, The Machine prova prima un altro modello compatibile con la chiave e avvia il primo controllo con quello. Se non ce ne sono, **Serve il tuo intervento** indica quale modello autorizzare, per esempio: «La tua chiave OpenAI non può usare GPT-6.1 Sol. Autorizzalo nel tuo progetto OpenAI oppure usa un’altra IA».

Su una Machine ospitata, **Scegli la tua IA** ti permette di incollare una nuova chiave, mentre **Usa l’IA inclusa** ti consente di passare subito all’IA inclusa. Quando la nuova chiave supera una breve prova, il primo controllo parte da solo.

Per altri limiti, una Machine ospitata che offre l’IA inclusa ti chiede cosa fare quando viene raggiunto un limite: «Hai raggiunto il limite di ChatGPT. Vuoi continuare con l’IA inclusa fino all’azzeramento?». **Usa l’IA inclusa** ti permette di riprendere subito il lavoro. In **IA** compare anche «Il tuo accesso funziona. Il limite si azzera alle 16:30». Non serve accedere di nuovo per superare un limite.

Dopo aver effettuato di nuovo l’accesso a ChatGPT o Claude, **IA** lo verifica con una breve domanda. Se funziona, la finestra si chiude da sola e una breve riga indica quale IA svolge il lavoro. Se non funziona, la finestra resta aperta e spiega il motivo. Dopo l’accesso a ChatGPT, la tua Machine si riavvia prima di riprendere, ci vuole circa un minuto.

Il tuo modello resta quello principale: l’IA inclusa lo sostituisce solo finché dura il limite e il pannello mostra «Uso l’IA inclusa fino all’azzeramento del limite di ChatGPT alle 18:30». Dopo l’azzeramento, il tuo modello riprende automaticamente il lavoro. Quando hai esaurito l’utilizzo mensile incluso, il limite torna ad applicarsi come prima.

Quando hai esaurito l’IA inclusa per il mese e hai effettuato l’accesso anche a ChatGPT o Claude, sarà quest’ultimo a svolgere il lavoro fino all’inizio del mese successivo. In cima al pannello compare un messaggio, per esempio «Hai esaurito l’IA inclusa fino al 1 gen. ChatGPT svolgerà il lavoro fino ad allora». In seguito, l’IA inclusa tornerà disponibile automaticamente. Una chiave API subentra solo se veniva già usata per il modello principale.

**Smetti di usare ChatGPT** interrompe l’uso di ChatGPT e la scelta resta valida anche nei mesi successivi. Puoi riattivarlo in Impostazioni, **Modello**.

Se non hai un’IA tua o anche la tua ha raggiunto il limite, il lavoro resta in attesa. In cima al pannello compare un messaggio, per esempio «Hai raggiunto il limite di utilizzo dell’IA inclusa. Si azzera il 1 gen». La riga può comparire con uno o due minuti di ritardo.

ChatGPT non avvisa la tua Machine quando il tuo piano torna disponibile, quindi in quel caso la riga non indica un orario. La richiesta resta attiva: l’attività mostra «La tua IA ha raggiunto il limite. Continuerò quando ci sarà spazio». La tua Machine ricontrolla ogni mezz’ora circa e riprende da sola.

Vuoi liberare spazio prima? Premi **Fallo** su un’attività o scrivi nella sua chat: verrà riprovata subito, al massimo una volta al minuto. Quando riesce, riprende anche il resto.

Se la sessione ChatGPT o Claude scade, un’attività resta in attesa allo stesso modo e mostra, per esempio, «La sessione di ChatGPT è terminata. Accedi di nuovo e continuerò». Le tue richieste non vengono annullate.

## Con un modello di riserva

Se la tua Machine ha un modello di riserva associato a un altro piano o provider, passa a quel modello quando viene raggiunto un limite e il lavoro non resta in attesa. In cima al pannello compare «Limite di ChatGPT raggiunto. Uso il modello di riserva». Se anche il modello di riserva smette di funzionare, il lavoro torna a essere messo in pausa.

Se il servizio IA di un’attività è sovraccarico o smette di rispondere per poco, l’attività continua con un modello di riserva funzionante che hai configurato, anche se ha già iniziato a usare degli strumenti. Se non c’è un modello di riserva funzionante, resta in attesa e riprova per un massimo di sei ore. Le nuove attività continuano a partire dal modello che usi di solito.

## Cambiare il modello principale

Il modello principale è quello che usa il resto di The Machine. Su una Machine ospitata, **Cambia la tua IA**, sotto il modello, ti permette di scegliere un’altra IA; per scegliere un altro modello della stessa IA, vai alla pagina di configurazione, sotto **La tua IA**. Sul tuo computer, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) e la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
