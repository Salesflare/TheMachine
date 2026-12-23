---
title: Modello
area: settings
summary: Quale modello IA ti risponde, quanto ragiona e quanto ha consumato dei limiti del tuo piano.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: fe618d84acdbdb10
---
In **Impostazioni**, **Modello** mostra quali modelli IA svolgono il tuo lavoro e come hai effettuato l’accesso, per esempio con ChatGPT. La riga di ogni modello indica a cosa serve: **Lettura e attività**, **Bozze** oppure **Lettura, attività e bozze**, se un solo modello fa tutto.

Le IA con cui chatti, come Claude o ChatGPT collegati alla tua Machine, sono separate: aggiungerne una, cambiarla o rimuoverla non modifica nulla qui. Vedi [Cambia o aggiungi un’IA](ai-connections.md#switch-or-add-an-ai).

## IA inclusa o il tuo modello

Se il tuo account ospitato lo consente, **IA** ti permette di scegliere **Inclusa** o **Il tuo modello** e di cambiare scelta in qualsiasi momento. Per usare l’IA inclusa non serve accedere e vengono usati modelli più piccoli, adatti all’uso quotidiano: per le bozze usa GPT-6.1 Terra, per tutto il resto GPT-6 Luna. Il tuo modello usa i modelli più potenti del tuo piano. Quando è attiva l’IA inclusa, una barra mostra quanto hai consumato questo mese e quando si azzera.

La barra è piena quando il tempo che resta nel mese non basta per la prossima richiesta.

Con l’IA inclusa vengono preparate in anticipo meno attività, a un ritmo che evita di esaurire il limite mensile.

**Il tuo modello** usa il tuo accesso a ChatGPT, Claude o un’altra IA. **Collega il tuo modello** apre la sezione La tua IA del tuo account, dove puoi accedere. Fino a quando non colleghi un modello tuo, l’IA inclusa continua a funzionare. Quando hai esaurito l’utilizzo incluso nel mese e non hai ancora una tua IA, viene mostrato anche **Collega il tuo modello**.

Passare all’IA inclusa dopo aver raggiunto il limite del tuo piano permette di riprendere subito il lavoro: i limiti del tuo piano non si applicano all’IA inclusa.

Il tuo modello subentra solo dopo aver risposto a un messaggio di prova. Se non risponde, l’IA inclusa continua a funzionare e **IA** spiega il motivo, per esempio «La tua IA non ha risposto in tempo.» o «Hai raggiunto il limite di utilizzo della tua IA.» **Riprova** invia un’altra richiesta al tuo modello.

Se una Machine ospitata non ha un’IA funzionante, per esempio perché non hai completato l’accesso a ChatGPT o Claude, lo trovi indicato in cima ad **Attività**: **Accedi di nuovo** apre la sezione La tua IA, mentre **Usa l’IA inclusa** avvia il lavoro con un solo tocco.

Su una Machine ospitata con accesso a ChatGPT, il modello principale è GPT-6.2 Sol: risponde più velocemente di GPT-6.1 Sol allo stesso prezzo.

Se termina il tuo accesso a ChatGPT, viene mostrato **Serve il tuo intervento**. Durante l’orario di lavoro, la tua Machine ti avvisa anche una volta con una notifica sul telefono, su Telegram e via email, in base alle tue impostazioni. Se dopo tre giorni non hai ancora effettuato l’accesso, ricevi un’altra email con il numero di messaggi in attesa. **Accedi di nuovo** riprende il lavoro in background. Lo stesso avviso vale per l’accesso ad altri modelli.

Se The Machine rinnova automaticamente il tuo accesso a ChatGPT, la riga mostra **Accesso mantenuto da The Machine**. Il rinnovo avviene in anticipo, in un momento tranquillo, mai mentre è in corso un’attività. Se la riga indica che il rinnovo non è attivo o continua a non riuscire, il tuo accesso funziona ancora e il team ne viene informato.

Su una Machine ospitata, l’accesso a Claude dura circa un anno. Con `claude auth login`, termina circa quattro settimane dopo che hai effettuato l’accesso. Tre giorni prima, viene mostrato **Serve il tuo intervento** e ricevi un’email. Quando l’accesso termina, ricevi una notifica e, se non è già stata inviata, anche l’email. Fino a quando non accedi di nuovo, il lavoro in background resta in pausa. **Accedi di nuovo** risolve il problema in un passaggio e il lavoro riprende subito.

Un piano personale di ChatGPT o Claude può usare per impostazione predefinita le tue chat per l’addestramento: **Disattiva l’addestramento con i tuoi dati** apre l’impostazione sul sito del provider e **Fatto** nasconde la riga.

## Vai direttamente a ChatGPT

Su un computer tuo, la tua Machine può mostrare **Continua con ChatGPT** in **Impostazioni**, **Modello** (per ora disattivato, `chatgpt_own_sign_in` in config.json). Le tue richieste vengono inviate direttamente a ChatGPT, così ricevi prima le risposte: risposte in chat, domande in Cerca e Aiuto e modifiche a una bozza. Come prima, l’utilizzo viene conteggiato nel tuo piano ChatGPT.

La tua domanda e i messaggi necessari per rispondere vengono inviati a OpenAI. Le domande di una persona della tua Fleet di famiglia non usano mai questo accesso.

L’accesso avviene sulla pagina di ChatGPT. Nell’app di The Machine, sul telefono o sul computer, e sul computer su cui gira la tua Machine, l’accesso viene ripristinato automaticamente. Se usi un altro browser, alla fine devi copiare un indirizzo: dopo aver confermato, viene mostrata una pagina che non si apre. Copia l’indirizzo e incollalo in **Impostazioni**, **Modello**.

La tua Machine conserva l’accesso solo sul proprio computer. Una volta effettuato l’accesso, puoi visualizzarlo e uscire da qualsiasi dispositivo.

Per usare un piano ChatGPT Business serve prima un’impostazione: un amministratore globale apre [questa pagina](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) e imposta **Usa il piano ChatGPT** su **Consentito**. Fino ad allora ChatGPT indica che l’organizzazione limita l’accesso. Non sei l’amministratore? **Copia una nota per loro** contiene il testo da inviare. Poi premi di nuovo **Continua con ChatGPT**.

Dopo aver effettuato l’accesso, **Anche per il lavoro che svolge da sola** è una seconda opzione, disattivata finché non la attivi: riguarda controlli, riepiloghi e bozze che prepara. Anche i messaggi per queste attività vengono inviati a OpenAI.

**Gestisci l’utilizzo** apre le impostazioni di ChatGPT, dove puoi vedere cosa hanno usato le tue app e impostare un limite per ciascuna. Quando viene mostrato **Limite di utilizzo raggiunto**, le risposte restano in attesa finché ChatGPT non è di nuovo disponibile.

**Esci** termina la sessione anche sul tuo computer. Il tuo altro accesso a ChatGPT resta invariato.

## Modello e ragionamento per le chat

In **Chat**, scegli il modello e il livello di ragionamento per le chat delle tue attività e per Aiuto. Vengono mostrati solo i modelli e i livelli disponibili con il tuo accesso.

Quando esce una versione più recente di un modello già presente nell’elenco, la tua Machine può aggiungerla al selettore. Controlla ogni giorno e dopo un aggiornamento o un nuovo accesso. Il modello attualmente selezionato resta selezionato e un modello che rimuovi resta rimosso. L’IA inclusa mantiene i propri modelli.

Più ragionamento aiuta a rispondere meglio alle domande difficili, ma è più lento e usa una parte maggiore del tuo piano. **Ragionamento ultra** usa assistenti per le domande più difficili e consuma di più. Una nuova Machine inizia con **Ragionamento basso**: offre buoni risultati consumando molto meno del tuo piano. Le modifiche si applicano dal messaggio successivo.

Per cambiare modello o livello di ragionamento solo per una chat, toccalo sotto la casella del messaggio. Per seguire le impostazioni, scegli di nuovo l’opzione Impostazioni.

I controlli, il tuo profilo e le bozze preparate in anticipo continuano a usare il proprio modello.

## Limiti

Se il tuo piano ha limiti di utilizzo, come i limiti di 5 ore e settimanali dei piani ChatGPT o Claude, viene mostrato quanto hai usato e quando si azzera ciascun limite. Consultare le informazioni non consuma il tuo piano.

## Spazio per le tue chat

Il lavoro in background lascia spazio alle tue chat. Si mette in pausa quando raggiunge circa il 65% del limite di 5 ore. I controlli dei nuovi messaggi continuano fino a circa il 90% del limite settimanale; il resto del lavoro usa circa un settimo del limite settimanale al giorno. Un accesso senza limiti, come una chiave API, non viene mai messo in pausa.

Se GPT Astra è il tuo modello principale, il lavoro in background usa il modello Sol idoneo più recente nell’elenco dello stesso provider. Se l’elenco non contiene un modello Sol, la tua Machine ne aggiunge uno quando trova un modello idoneo. Fino ad allora, o se rimuovi l’unico Sol, il lavoro in background continua a usare il tuo modello principale. Astra non viene usato come modello di riserva in background. Le tue chat continuano a usare il modello scelto.

Se hai effettuato l’accesso a ChatGPT e usi una versione di OpenClaw precedente a 2026.11.10, quando è consentito il lavoro in background usa GPT-6.1 Sol al posto di GPT-6.2 Sol. In quella versione GPT-6.2 Sol non riutilizza le istruzioni salvate nella cache, quindi consuma una parte maggiore del tuo piano.

Prima di un controllo, un modello piccolo (GPT-6 Luna con ChatGPT, Haiku con Claude) filtra newsletter, promozioni e avvisi delle app che chiaramente non richiedono intervento, così i controlli consumano meno del tuo piano. Restano comunque consultabili. I messaggi scritti da una persona, le fatture, gli avvisi di sicurezza e i codici di accesso vengono sempre controllati.

## Prima di raggiungere un limite

Se il tuo piano ChatGPT ha azzeramenti disponibili, in Attività compare un breve avviso quando il lavoro in background rallenta: intorno al 65% del limite di 5 ore o al 90% di quello settimanale. L’avviso indica quanto hai usato e quanti azzeramenti restano. **Usa un azzeramento** riavvia i limiti dopo la tua conferma. × nasconde l’avviso fino all’azzeramento del limite. Se non hai azzeramenti, non compare nulla.

Su una Machine ospitata, la tua Machine può rilevare e usare gli azzeramenti dopo che Codex sulla tua Machine ha effettuato l’accesso allo stesso account ChatGPT. Fino ad allora, in Attività e Impostazioni compare **Attiva i ripristini**. Apre il passaggio di Codex nella pagina di configurazione, dove accedi con un codice, come per ChatGPT.

## Quando raggiungi un limite

In cima alla dashboard viene indicato quale limite hai raggiunto e quando si azzera. Il lavoro resta in attesa e poi riprende da dove si era fermato. Non perdi nulla. Se il tuo piano ChatGPT ha azzeramenti, **Usa un azzeramento** riavvia i limiti. Su una Machine ospitata senza accesso a Codex, **Attiva i ripristini** apre invece la pagina di configurazione. Altrimenti, **Vedi gli azzeramenti in ChatGPT** apre la pagina di ChatGPT.

Se raggiungi il limite prima della prima lettura, Attività lo indica e la prima lettura si avvia automaticamente quando il limite si azzera. Se l’account associato a una chiave API ha esaurito i crediti, aggiungine altri tramite il provider: la prima lettura si avvia automaticamente entro pochi minuti. Una chiave API senza limiti di utilizzo consultabili, come una chiave Gemini gratuita, viene considerata limitata se il provider continua a rifiutarla. In tal caso il lavoro resta in attesa per mezz’ora tra un tentativo e l’altro.

I limiti delle chiavi gratuite sono troppo bassi per la tua Machine e aspettare non risolve il problema. Quando una chiave gratuita, o una chiave Gemini che non supera un breve test, raggiunge il limite, viene mostrato **Serve il tuo intervento** con il messaggio «La tua chiave IA raggiunge continuamente i limiti, come succede con le chiavi gratuite». Usa una chiave con la fatturazione attiva. Su una Machine ospitata, **Scegli la tua IA** apre la sezione La tua IA e **Usa l’IA inclusa** permette di passare all’IA inclusa con un solo tocco.

Se la tua IA non risponde in tempo al breve test o OpenClaw è ancora in avvio, Attività indica «La tua IA non ha ancora risposto. Riproverà tra qualche minuto.» Non devi fare nulla: il test viene ripetuto automaticamente.

Se il provider della tua IA rifiuta la chiave API o la fatturazione prima della prima lettura, per esempio perché la chiave è stata eliminata, la prima lettura resta in attesa. Viene mostrato **Serve il tuo intervento** con il messaggio «La tua chiave API ha smesso di funzionare. Controlla i crediti, aggiungi una nuova chiave o usa un’altra IA».

Su una Machine ospitata, **Scegli la tua IA** apre la sezione La tua IA, dove puoi incollare una nuova chiave, mentre **Usa l’IA inclusa** permette di passare all’IA inclusa con un solo tocco. Quando la nuova chiave risponde a un breve test, la prima lettura si avvia automaticamente.

Per gli altri limiti, se una Machine ospitata offre l’IA inclusa, quando raggiungi il limite ti chiede: «Hai raggiunto il limite di ChatGPT. Vuoi continuare con l’IA inclusa fino all’azzeramento?» **Usa l’IA inclusa** ti permette di riprendere subito il lavoro. Lo stesso avviso compare nel passaggio IA della pagina di configurazione.

Il tuo modello resta quello principale: l’IA inclusa lo sostituisce solo finché dura il limite e la dashboard indica «Uso l’IA inclusa fino all’azzeramento del limite di ChatGPT alle 18:30». Dopo l’azzeramento, il tuo modello riprende automaticamente. Una volta esaurito l’utilizzo mensile dell’IA inclusa, il limite resta in vigore come prima.

Quando hai esaurito l’utilizzo mensile dell’IA inclusa e hai effettuato l’accesso anche a ChatGPT o Claude, quel servizio svolge il lavoro fino al mese successivo. In cima alla dashboard viene indicato, per esempio: «Hai esaurito l’IA inclusa fino al 1 gennaio. Fino ad allora, ChatGPT svolge il lavoro». Poi l’IA inclusa torna disponibile automaticamente. Una chiave API subentra solo se era già usata per il modello principale.

**Smetti di usare ChatGPT** disattiva questa opzione anche per i mesi successivi. Puoi riattivarla in Impostazioni, **Modello**.

Se non hai una tua IA o anche la tua ha raggiunto il limite, il lavoro resta in attesa. In cima alla dashboard viene indicato, per esempio: «Hai raggiunto il limite di utilizzo dell’IA inclusa. Si azzera il 1 gennaio».

## Con un modello di riserva

Se la tua Machine ha un modello di riserva associato a un altro piano o provider, subentra quando raggiungi un limite e il lavoro non resta in attesa. In cima alla dashboard viene mostrato «Hai raggiunto il limite di ChatGPT, uso il modello di riserva». Se il modello di riserva smette di funzionare, il lavoro torna a essere messo in pausa.

Se il servizio IA di un’attività è sovraccarico o smette per poco di rispondere, l’attività continua con un modello di riserva funzionante che hai configurato, anche se ha già iniziato a usare gli strumenti. Se non è disponibile un modello di riserva funzionante, resta in attesa e riprova per un massimo di sei ore. Le nuove attività continuano a usare il modello abituale.

## Cambiare il modello principale

Il modello principale è quello usato dal resto di The Machine. Su una Machine ospitata, puoi cambiarlo nella pagina di configurazione, in La tua IA, oppure con **Cambia metodo di accesso** in **IA**. Sul tuo computer, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) e la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
