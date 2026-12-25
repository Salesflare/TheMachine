---
title: Modello
area: settings
summary: Quale modello IA ti risponde, quanto ragiona e quanto ha consumato dei limiti del tuo piano.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: ae98b017b8d10fd6
---
In **Impostazioni**, **Modello** puoi vedere quali modelli IA svolgono le attività e come hai effettuato l’accesso, per esempio con ChatGPT. La riga di ogni modello indica a cosa serve: **Lettura e attività**, **Bozze** oppure **Lettura, attività e bozze**, se un solo modello fa tutto.

Le IA con cui chatti, come Claude o ChatGPT collegato alla tua Machine, sono separate: aggiungerne, cambiarne o rimuoverne una non modifica nulla qui. Scopri come [cambiare o aggiungere un’IA](ai-connections.md#switch-or-add-an-ai).

## IA inclusa o il tuo modello

Se il tuo account ospitato lo permette, **IA** ti consente di scegliere **Inclusa** o **Il tuo modello** e di cambiare scelta quando vuoi. L’IA inclusa non richiede l’accesso e usa modelli più piccoli, adatti all’uso quotidiano: le bozze usano GPT-6.1 Terra, tutto il resto GPT-6 Luna. Il tuo modello usa quelli più potenti del tuo piano. Quando usi l’IA inclusa, una barra mostra quanto hai consumato questo mese e quando si azzera.

La barra è piena quando ciò che resta del mese non basta per la prossima richiesta.

Con l’IA inclusa, vengono preparate in anticipo meno attività, con un ritmo che evita di esaurire il limite mensile.

**Il tuo modello** usa il tuo accesso a ChatGPT, Claude o un’altra IA. **Collega il tuo modello** apre la sezione La tua IA del tuo account, dove puoi accedere. Finché non colleghi un tuo modello, **IA** lo indica e l’IA inclusa continua a funzionare. Quando hai esaurito l’uso mensile incluso e non hai ancora una tua IA, compare anche **Collega il tuo modello**.

Passare all’IA inclusa dopo aver raggiunto il limite del tuo piano ti permette di continuare subito a lavorare: i limiti del tuo piano non valgono per l’IA inclusa.

Il tuo modello subentra solo dopo aver risposto a un messaggio di prova. Se non risponde, l’IA inclusa continua a funzionare e **IA** spiega il motivo, per esempio «La tua IA non ha risposto in tempo» oppure «Hai raggiunto il limite di utilizzo della tua IA». **Riprova** prova di nuovo a usare il tuo modello.

Se una Machine ospitata non ha un’IA funzionante, per esempio perché l’accesso a ChatGPT o Claude non è stato completato, in cima ad **Attività** compare un avviso: **Accedi di nuovo** apre la sezione La tua IA, mentre **Usa l’IA inclusa** ti permette di riprendere il lavoro con un solo tocco.

Su una Machine ospitata con accesso a ChatGPT, il modello principale è GPT-6.2 Sol: risponde più velocemente di GPT-6.1 Sol allo stesso prezzo.

Se il tuo accesso a ChatGPT scade, compare **Serve il tuo intervento**. Se hai già usato l’IA inclusa su questa Machine, continuerà a svolgere le attività finché non accedi di nuovo.

Durante l’orario di lavoro, la tua Machine ti avvisa una volta con una notifica sul telefono, su Telegram e via email, in base alle tue impostazioni. Se dopo tre giorni non hai ancora effettuato l’accesso, ricevi un’altra email con il numero di messaggi in attesa. **Accedi di nuovo** per riprendere il lavoro in background. Lo stesso avviso vale per gli accessi agli altri modelli.

Quando The Machine rinnova automaticamente il tuo accesso a ChatGPT, la riga mostra **Accesso mantenuto da The Machine**. Il rinnovo avviene in anticipo, in un momento tranquillo, mai mentre è in corso un’attività. Se la riga indica che il rinnovo non è attivo o continua a non riuscire, il tuo accesso funziona comunque e il team ne viene informato.

Su una Machine ospitata, l’accesso a Claude dura circa un anno. Con `claude auth login`, scade circa quattro settimane dopo l’accesso. Tre giorni prima della scadenza, compare **Serve il tuo intervento** e ricevi un’email. Alla scadenza, ricevi una notifica e, se non è già stata inviata, anche l’email. Finché non accedi di nuovo, il lavoro in background resta in pausa. **Accedi di nuovo** risolve il problema in un solo passaggio e il lavoro riprende subito.

Un piano personale ChatGPT o Claude potrebbe usare le tue chat per l’addestramento per impostazione predefinita: **Disattiva l’addestramento con i tuoi dati** apre l’impostazione sul sito del provider, mentre **Fatto** nasconde la riga.

## Vai direttamente a ChatGPT

Con un piano ChatGPT puoi accedere a ChatGPT direttamente da The Machine, in **Impostazioni**, **Modello**. Le tue richieste vengono inviate direttamente a ChatGPT, così ricevi le risposte prima: risposte in chat, domande in Cerca e Aiuto, modifiche a una bozza. Come sempre, l’utilizzo viene conteggiato nel tuo piano ChatGPT. Disponibile solo con ChatGPT Go, Plus, Pro o Business.

Se la tua Machine usa già il tuo piano ChatGPT, in **Attività** potrebbe comparire una scheda che ti chiede di accedere di nuovo. Finché non lo fai, tutto continua a funzionare come prima. **Più tardi** nasconde la scheda per una settimana, per alcune volte. Il pulsante resta in **Impostazioni**, **Modello**.

Dopo l’accesso, la tua Machine passa automaticamente a ChatGPT. Se il tuo piano non include un modello che hai scelto, o se qualcuno della tua famiglia fa domande alla tua Machine, continua a funzionare come prima e **Impostazioni**, **Modello** spiega il motivo.

Se ChatGPT termina l’accesso, la tua Machine torna a funzionare come prima e ti chiede di accedere di nuovo.

In **Anche per il lavoro che svolge da sola** puoi scegliere se usare questo accesso anche per controlli, riepiloghi e bozze.

La tua domanda e i messaggi necessari per rispondere vengono inviati a OpenAI. Se attivi l’opzione, vengono inviati anche i contenuti che legge per preparare controlli, riepiloghi e bozze. Le domande di chi fa parte della tua famiglia non usano mai questo accesso.

L’accesso avviene sulla pagina di ChatGPT. Nell’app The Machine, sul telefono o sul computer, e sul computer su cui gira la tua Machine, torni automaticamente con l’accesso effettuato. Se usi un altro browser, devi copiare un indirizzo alla fine: dopo aver dato il consenso, compare una pagina che non si apre. Copiane l’indirizzo e incollalo in **Impostazioni**, **Modello**.

L’accesso viene salvato solo sul computer o sul server su cui gira la tua Machine. Una volta effettuato l’accesso, puoi vedere che è attivo e uscire da qualsiasi dispositivo.

Per usare un piano ChatGPT Business, prima serve un’impostazione: un amministratore globale deve aprire [questa pagina](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) e impostare **Use ChatGPT plan** su **Allowed**. Fino ad allora, ChatGPT indica che l’organizzazione limita l’accesso. Non sei l’amministratore? **Copia una nota per loro** contiene il testo da inviare. Poi accedi di nuovo.

Dopo l’accesso, **Anche per il lavoro che svolge da sola** è una seconda opzione, disattivata finché non la attivi: riguarda controlli, riepiloghi e bozze che la tua Machine prepara. Anche i messaggi necessari vengono inviati a OpenAI.

**Gestisci l’utilizzo** apre le impostazioni di ChatGPT, dove puoi vedere quanto hanno usato le tue app e impostare un limite per ciascuna. Quando compare **Limite di utilizzo raggiunto**, le risposte restano in attesa finché ChatGPT non può riprendere.

**Esci** termina l’accesso qui e sul tuo computer. L’altro tuo accesso a ChatGPT non cambia.

## Modello e ragionamento per le chat

In **Chat** scegli il modello e il livello di ragionamento per le chat sulle attività e per Aiuto. Vedrai solo i modelli e i livelli disponibili con il tuo accesso.

Quando esce una nuova versione di un modello già presente nell’elenco, la tua Machine può aggiungerla al selettore. Controlla ogni giorno e dopo un aggiornamento o un accesso. Il modello selezionato non cambia e un modello che rimuovi resta rimosso. L’IA inclusa usa i suoi modelli.

Un ragionamento più approfondito migliora le risposte alle domande difficili, ma richiede più tempo e consuma di più il tuo piano. **Ragionamento ultra** coinvolge assistenti per le domande più difficili e consuma più di tutti gli altri livelli. Una nuova Machine inizia con **Ragionamento basso**: offre buoni risultati consumando molto meno del tuo piano. Le modifiche valgono dal messaggio successivo.

Per cambiare il modello o il livello di ragionamento solo per una chat, tocca quello indicato sotto la casella del messaggio. Scegli di nuovo l’opzione Impostazioni per seguire le impostazioni generali.

I controlli, il tuo profilo e le bozze preparate in anticipo usano ciascuno il proprio modello.

## Limiti

Se il tuo piano ha limiti di utilizzo, come i limiti di 5 ore e settimanali dei piani ChatGPT o Claude, puoi vedere quanto hai consumato e quando si azzera ciascun limite. Consultare queste informazioni non consuma il tuo piano.

## Spazio per le tue chat

Il lavoro in background lascia spazio alle tue chat. Si mette in pausa quando raggiungi circa il 65% del limite di 5 ore. I controlli dei nuovi messaggi continuano fino a circa il 90% del limite settimanale; per le altre attività viene usato circa un settimo del limite settimanale al giorno. Un accesso senza limiti, come una chiave API, non viene mai messo in pausa.

Se GPT Astra è il tuo modello principale, il lavoro in background usa il modello Sol idoneo più recente presente nell’elenco, dello stesso provider. Se non c’è un modello Sol, la tua Machine ne aggiunge uno quando ne trova uno idoneo. Fino ad allora, o se rimuovi l’unico modello Sol, il lavoro in background continua a usare il modello principale. Astra non viene usato come modello di riserva per il lavoro in background. Le tue chat continuano a usare il modello scelto.

Con un accesso a ChatGPT e una versione di OpenClaw precedente a 2026.11.10, il lavoro in background usa GPT-6.1 Sol al posto di GPT-6.2 Sol, se disponibile. In questa versione GPT-6.2 Sol non riutilizza le istruzioni memorizzate nella cache, quindi consuma di più il tuo piano.

Prima di un controllo, un modello più piccolo (GPT-6 Luna con ChatGPT, Haiku con Claude) mette da parte newsletter, promozioni e notifiche delle app che chiaramente non richiedono interventi, così i controlli consumano meno del tuo piano. Restano comunque ricercabili. I messaggi scritti da una persona, le bollette, gli avvisi di sicurezza e i codici di accesso vengono sempre controllati.

## Prima di raggiungere un limite

Se il tuo piano ChatGPT ha azzeramenti disponibili, in Attività compare una breve notifica quando il lavoro in background rallenta: intorno al 65% del limite di 5 ore o al 90% del limite settimanale. La notifica indica quanto hai consumato e quanti azzeramenti restano. **Usa un azzeramento** azzera i limiti dopo la tua conferma. × nasconde la notifica finché il limite non si azzera. Se non hai azzeramenti disponibili, non compare nulla.

Su una Machine ospitata, la tua Machine rileva e usa gli azzeramenti quando Codex sulla tua Machine ha effettuato l’accesso allo stesso account ChatGPT. Fino ad allora, in Attività e nelle Impostazioni compare **Attiva i ripristini**. Apre il passaggio Codex della pagina di configurazione, dove accedi con un codice, come per ChatGPT.

## Quando raggiungi un limite

In cima alla dashboard puoi vedere quale limite hai raggiunto e quando si azzera. Il lavoro resta in attesa e poi riprende da dove si era interrotto. Non perdi nulla. Se il tuo piano ChatGPT ha azzeramenti disponibili, **Usa un azzeramento** azzera i limiti. Se hai una Machine ospitata senza Codex connesso, **Attiva i ripristini** apre la pagina di configurazione. Altrimenti, **Vedi gli azzeramenti in ChatGPT** apre la pagina di ChatGPT.

Se raggiungi il limite prima del primo controllo, in Attività compare un avviso e il primo controllo si avvia automaticamente quando il limite si azzera. Se l’account associato a una chiave API ha esaurito i crediti, aggiungine altri con il tuo provider: il primo controllo si avvia automaticamente entro pochi minuti. Una chiave API senza limiti di utilizzo consultabili, come una chiave Gemini gratuita, viene considerata limitata se il provider continua a rifiutarla: in tal caso, il lavoro resta in attesa per mezz’ora tra un tentativo e l’altro.

I limiti delle chiavi gratuite sono troppo bassi per la tua Machine e aspettare non risolve il problema. Quando una chiave gratuita, o una chiave Gemini che non supera un breve test, raggiunge il limite, compare **Serve il tuo intervento** con il messaggio «La tua chiave IA continua a raggiungere i limiti, come succede con le chiavi gratuite». Usa una chiave con la fatturazione attiva. Su una Machine ospitata, **Scegli la tua IA** apre la sezione La tua IA, mentre **Usa l’IA inclusa** ti permette di passare all’IA inclusa con un solo tocco.

Se la tua IA non risponde in tempo al breve test, o è ancora in fase di avvio, in Attività compare il messaggio «La tua IA non ha ancora risposto. Riproverà tra qualche minuto». Non devi fare nulla: il test viene ripetuto automaticamente.

Se il provider della tua IA rifiuta la chiave API o la fatturazione prima del primo controllo, per esempio perché la chiave è stata eliminata, il controllo resta in attesa. **Serve il tuo intervento** mostra il messaggio «La tua chiave API ha smesso di funzionare. Controlla i crediti, aggiungi una nuova chiave o usa un’altra IA».

Su una Machine ospitata, **Scegli la tua IA** apre la sezione La tua IA, dove puoi incollare una nuova chiave, mentre **Usa l’IA inclusa** ti permette di passare all’IA inclusa con un solo tocco. Quando la nuova chiave supera un breve test, il primo controllo si avvia automaticamente.

Per gli altri limiti, una Machine ospitata che offre l’IA inclusa ti chiede cosa fare quando raggiungi il limite: «Hai raggiunto il limite di ChatGPT. Vuoi continuare con l’IA inclusa fino all’azzeramento?» **Usa l’IA inclusa** ti permette di riprendere subito il lavoro. Lo stesso messaggio compare nella sezione IA della pagina di configurazione.

Il tuo modello resta quello principale: l’IA inclusa lo sostituisce solo finché dura il limite. Nella dashboard compare il messaggio «Uso l’IA inclusa fino all’azzeramento del limite di ChatGPT alle 18:30». Dopo l’azzeramento, il tuo modello riprende automaticamente. Quando esaurisci l’utilizzo mensile incluso, il lavoro resta in attesa come prima.

Quando esaurisci l’utilizzo mensile dell’IA inclusa e hai anche effettuato l’accesso a ChatGPT o Claude, sarà uno di questi a svolgere le attività fino al mese successivo. In cima alla dashboard compare un messaggio, per esempio «Hai esaurito l’IA inclusa fino al 1 gen. ChatGPT svolgerà le attività fino ad allora». Poi l’IA inclusa riprende automaticamente. Una chiave API subentra solo se era già usata per il modello principale.

**Smetti di usare ChatGPT** interrompe questa modalità, anche nei mesi successivi. Puoi riattivarla in Impostazioni, **Modello**.

Se non hai una tua IA, o se anche la tua IA ha raggiunto il limite, il lavoro resta in attesa. In cima alla dashboard compare un messaggio, per esempio «Hai raggiunto il limite di utilizzo dell’IA inclusa. Si azzera il 1 gen.».

## Con un modello di riserva

Se la tua Machine ha un modello di riserva associato a un altro piano o provider, subentra quando raggiungi un limite e il lavoro non resta in attesa. In cima alla dashboard compare «Limite di ChatGPT raggiunto, uso il modello di riserva». Se il modello di riserva smette di funzionare, il lavoro torna in pausa.

Se il servizio IA di un’attività è sovraccarico o smette brevemente di rispondere, l’attività continua con un modello di riserva funzionante che hai configurato, anche se ha già iniziato a usare gli strumenti. Se non c’è un modello di riserva funzionante, l’attività resta in attesa e riprova per un massimo di sei ore. Le nuove attività vengono comunque avviate con il modello che usi di solito.

## Cambia il modello principale

Il modello principale è quello che usa il resto di The Machine. Su una Machine ospitata, puoi cambiarlo nella pagina di configurazione, alla voce La tua IA, oppure con **Cambia metodo di accesso** in **IA**. Se usi il tuo computer, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) e la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
