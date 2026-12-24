---
title: Modello
area: settings
summary: Quale modello di IA risponde per te, quanto ragiona e quanto ha usato dei limiti del tuo piano.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 8eaef1e8ef13437c
---
In **Impostazioni**, **Modello** puoi vedere quali modelli di IA svolgono le tue attività e come hai effettuato l’accesso, per esempio con ChatGPT. La riga di ogni modello indica a cosa serve: **Lettura e attività**, **Bozze** o **Lettura, attività e bozze**, se un solo modello si occupa di tutto.

Le IA con cui chatti, come Claude o ChatGPT collegato alla tua Machine, sono separate: aggiungerne una, cambiarla o rimuoverla non modifica nulla qui. Scopri di più in [Cambia o aggiungi un’IA](ai-connections.md#switch-or-add-an-ai).

## IA inclusa o il tuo modello

Se il tuo account ospitato lo prevede, **IA** ti permette di scegliere **Inclusa** o **Il tuo modello** e di cambiare scelta in qualsiasi momento. L’IA inclusa non richiede l’accesso e usa modelli più piccoli, adatti all’uso quotidiano: per le bozze usa GPT-6.1 Terra, per tutto il resto GPT-6 Luna. Il tuo modello usa i modelli più potenti del tuo piano. Quando è attiva l’IA inclusa, una barra mostra quanto hai consumato questo mese e quando si azzera.

La barra è piena quando l’utilizzo che resta per il mese non basta per la prossima richiesta.

Con l’IA inclusa, vengono preparate in anticipo meno attività, così da non esaurire mai il limite mensile.

**Il tuo modello** usa l’accesso al tuo account ChatGPT, Claude o un’altra IA. **Collega il tuo modello** apre la sezione La tua IA del tuo account, dove puoi accedere. Finché non colleghi un tuo modello, **IA** te lo segnala e l’IA inclusa continua a funzionare. Quando hai esaurito l’utilizzo mensile incluso e non hai ancora collegato una tua IA, vedrai anche **Collega il tuo modello**.

Se passi all’IA inclusa dopo aver raggiunto il limite del tuo piano, il lavoro può riprendere subito: i limiti del tuo piano non si applicano all’IA inclusa.

Il tuo modello subentra solo dopo aver risposto a un messaggio di prova. Se non risponde, l’IA inclusa continua a funzionare e **IA** spiega il motivo, per esempio «La tua IA non ha risposto in tempo» o «Hai raggiunto il limite di utilizzo della tua IA». **Riprova** invia un’altra richiesta al tuo modello.

Se una Machine ospitata non ha un’IA funzionante, per esempio perché l’accesso a ChatGPT o Claude non è stato completato, in cima ad **Attività** appare un avviso: **Accedi di nuovo** apre la sezione La tua IA, mentre **Usa l’IA inclusa** fa ripartire il lavoro con un solo tocco.

Su una Machine ospitata con accesso a ChatGPT, il modello principale è GPT-6.2 Sol: risponde più rapidamente di GPT-6.1 Sol allo stesso prezzo.

Se la sessione ChatGPT scade, appare **Serve il tuo intervento**. Durante l’orario di lavoro, la tua Machine te lo segnala una volta anche con una notifica sul telefono, su Telegram e via email, in base alle tue impostazioni. Se dopo tre giorni hai ancora effettuato la disconnessione, ricevi un’altra email con il numero di messaggi in attesa. **Accedi di nuovo** riattiva il lavoro in background. Lo stesso avviso vale per gli accessi ad altri modelli.

Se The Machine rinnova automaticamente il tuo accesso a ChatGPT, la riga mostra **Accesso mantenuto da The Machine**. Il rinnovo avviene in anticipo, in un momento tranquillo e mai mentre è in corso un’attività. Se la riga indica che il rinnovo non è attivo o continua a non riuscire, il tuo accesso funziona comunque e il team ne viene informato.

Su una Machine ospitata, l’accesso a Claude dura circa un anno. Con `claude auth login`, scade circa quattro settimane dopo l’accesso. Tre giorni prima appare **Serve il tuo intervento** e ricevi un’email. Alla scadenza ricevi una notifica e, se non è già stata inviata, anche l’email. Il lavoro in background resta in attesa finché non accedi di nuovo. **Accedi di nuovo** risolve il problema in un solo passaggio e il lavoro riparte subito.

Un piano personale ChatGPT o Claude potrebbe usare le tue chat per l’addestramento, per impostazione predefinita: **Disattiva l’addestramento con i tuoi dati** apre questa impostazione sul sito del provider, mentre **Fatto** nasconde la riga.

## Vai direttamente a ChatGPT

Su un computer di tua proprietà, la tua Machine può mostrare **Continua con ChatGPT** in **Impostazioni**, **Modello** (per ora disattivato, `chatgpt_own_sign_in` in config.json). Le richieste vengono inviate direttamente a ChatGPT, così le risposte arrivano prima: risposte, domande in Cerca e Aiuto e modifiche alle bozze. Come prima, l’utilizzo viene conteggiato nel tuo piano ChatGPT.

La tua domanda e i messaggi necessari per rispondere vengono inviati a OpenAI. Una domanda fatta da un familiare non usa mai questo accesso.

L’accesso avviene sulla pagina di ChatGPT. Nell’app di The Machine, sul telefono o sul computer, e sul computer su cui gira la tua Machine, torni alla sessione già aperta automaticamente. In un altro browser, alla fine devi copiare un indirizzo: dopo aver confermato, si apre una pagina che non si carica. Copia il suo indirizzo e incollalo in **Impostazioni**, **Modello**.

La tua Machine conserva l’accesso solo sul proprio computer. Dopo aver effettuato l’accesso, puoi vederlo e uscire da qualsiasi dispositivo.

Per un piano ChatGPT Business serve prima un’impostazione: un amministratore globale deve aprire [questa pagina](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) e impostare **Usa il piano ChatGPT** su **Consentito**. Fino ad allora, ChatGPT segnala che l’organizzazione limita l’accesso. Non sei l’amministratore? **Copia una nota per loro** contiene il testo da inviare. Poi premi di nuovo **Continua con ChatGPT**.

Dopo aver effettuato l’accesso, **Anche per il lavoro che svolge da sola** è una seconda opzione, disattivata finché non la attivi: riguarda controlli, briefing e bozze che la tua Machine prepara. Anche i messaggi necessari vengono inviati a OpenAI.

**Gestisci l’utilizzo** apre le impostazioni di ChatGPT, dove puoi vedere quanto hanno usato le tue app e impostare un limite per ognuna. Quando appare **Limite di utilizzo raggiunto**, le risposte restano in attesa finché ChatGPT non torna disponibile.

**Esci** termina la sessione lì e sul tuo computer. La tua altra sessione ChatGPT resta invariata.

## Modello e ragionamento per le chat

In **Chat**, scegli il modello e il livello di ragionamento per le chat delle tue attività e per Aiuto. Vedrai solo i modelli e i livelli disponibili con il tuo accesso.

Quando esce una versione più recente di un modello già nell’elenco, la tua Machine può aggiungerla al selettore. Controlla ogni giorno e dopo un aggiornamento o un nuovo accesso. Il modello attuale resta selezionato e un modello che rimuovi resta rimosso. L’IA inclusa mantiene i propri modelli.

Un ragionamento più approfondito migliora le risposte alle domande difficili, ma è più lento e usa una quantità maggiore del tuo piano. **Ragionamento ultra** coinvolge assistenti per le domande più difficili e usa la quantità maggiore. Una nuova Machine parte da **Ragionamento basso**, che offre buoni risultati usando molto meno del tuo piano. Le modifiche si applicano dal messaggio successivo.

Per modificare l’impostazione solo per una chat, tocca il modello o il livello di ragionamento sotto la casella del messaggio. Scegli di nuovo l’opzione Impostazioni per seguire le impostazioni generali.

I controlli, il tuo profilo e le bozze preparate in anticipo mantengono il proprio modello.

## Limiti

Se il tuo piano ha limiti di utilizzo, come i limiti di 5 ore e settimanali di un piano ChatGPT o Claude, vedrai quanto ne hai usato e quando si azzera ciascun limite. Le ricerche non usano il tuo piano.

## Spazio per le tue chat

Il lavoro in background lascia spazio alle tue chat. Si mette in pausa quando raggiunge circa il 65% del limite di 5 ore. I controlli dei nuovi messaggi continuano fino a circa il 90% del limite settimanale; le altre attività usano circa un settimo del limite settimanale al giorno. Un accesso senza limiti, come una chiave API, non viene mai messo in pausa.

Se GPT Astra è il tuo modello principale, il lavoro in background usa il modello Sol idoneo più recente del tuo elenco, dello stesso provider. Se nell’elenco non c’è un modello Sol, la tua Machine ne aggiunge uno quando ne trova uno idoneo. Fino ad allora, o se rimuovi l’unico Sol, il lavoro in background continua a usare il modello principale. Astra non viene usato come modello di riserva per il lavoro in background. Le tue chat continuano a usare il modello che hai scelto.

Se hai effettuato l’accesso a ChatGPT e usi OpenClaw precedente alla versione 2026.11.10, quando consentito il lavoro in background usa GPT-6.1 Sol al posto di GPT-6.2 Sol. In questa versione GPT-6.2 Sol non riutilizza le istruzioni memorizzate nella cache, quindi usa una quantità maggiore del tuo piano.

Prima di un controllo, un modello più piccolo (GPT-6 Luna con ChatGPT, Haiku con Claude) mette da parte newsletter, promozioni e avvisi delle app che chiaramente non richiedono interventi, così i controlli usano meno del tuo piano. Questi messaggi restano consultabili. I messaggi scritti da una persona, le bollette, gli avvisi di sicurezza e i codici di accesso vengono sempre controllati.

## Prima di raggiungere un limite

Se il tuo piano ChatGPT ha azzeramenti disponibili, quando il lavoro in background rallenta Attività mostra una breve notifica: circa al 65% del limite di 5 ore o al 90% del limite settimanale. Indica quanto hai usato e quanti azzeramenti restano. **Usa un azzeramento** riavvia i limiti dopo la tua conferma. × nasconde la notifica fino all’azzeramento del limite. Se non hai azzeramenti disponibili, non appare nulla.

Su una Machine ospitata, la tua Machine vede e usa gli azzeramenti quando Codex sulla tua Machine ha effettuato l’accesso allo stesso account ChatGPT. Fino ad allora, in Attività e nelle Impostazioni appare **Attiva i ripristini**. Apre la sezione Codex della pagina di configurazione, dove accedi con un codice, come per ChatGPT.

## Quando raggiungi un limite

In cima alla dashboard viene indicato quale limite è stato raggiunto e quando si azzera. Il lavoro resta in attesa, poi riprende da dove si era interrotto. Non perdi nulla. Se il tuo piano ChatGPT ha azzeramenti disponibili, **Usa un azzeramento** riavvia i limiti. Su una Machine ospitata senza Codex connesso, **Attiva i ripristini** apre invece la pagina di configurazione. In caso contrario, **Vedi gli azzeramenti in ChatGPT** apre la pagina di ChatGPT.

Se il limite viene raggiunto prima che tu dia una prima occhiata, Attività te lo segnala e la prima occhiata parte automaticamente quando il limite si azzera. Se l’account associato a una chiave API ha esaurito i crediti, aggiungine tramite il provider: la prima occhiata partirà automaticamente entro pochi minuti. Una chiave API senza limiti di utilizzo consultabili, come una chiave Gemini gratuita, viene considerata limitata se il provider continua a rifiutarla. In questo caso il lavoro resta in attesa per mezz’ora tra un tentativo e l’altro.

I limiti di una chiave gratuita sono troppo bassi per la tua Machine e aspettare non risolve il problema. Quando una chiave gratuita, o una chiave Gemini che non riesce a completare un breve test, raggiunge il limite, **Serve il tuo intervento** mostra «La tua chiave IA continua a raggiungere i limiti, come succede con le chiavi gratuite». Usa una chiave con la fatturazione attiva. Su una Machine ospitata, **Scegli la tua IA** apre la sezione La tua IA e **Usa l’IA inclusa** passa all’IA inclusa con un solo tocco.

Se la tua IA non risponde in tempo al breve test o OpenClaw è ancora in avvio, in Attività appare «La tua IA non ha ancora risposto. Riproverà tra qualche minuto». Non devi fare nulla: il test viene ripetuto automaticamente.

Se prima che tu dia una prima occhiata il provider della tua IA rifiuta la chiave API o il relativo pagamento, per esempio perché la chiave è stata eliminata, la prima occhiata resta in attesa. **Serve il tuo intervento** mostra «La tua chiave API ha smesso di funzionare. Controlla i crediti, aggiungi una nuova chiave o usa un’altra IA».

Su una Machine ospitata, **Scegli la tua IA** apre la sezione La tua IA, dove puoi incollare una nuova chiave, mentre **Usa l’IA inclusa** passa all’IA inclusa con un solo tocco. Quando la nuova chiave risponde a un breve test, la prima occhiata parte automaticamente.

Per gli altri limiti, quando il limite viene raggiunto una Machine ospitata che offre l’IA inclusa chiede: «Hai raggiunto il limite di ChatGPT. Vuoi continuare con l’IA inclusa fino all’azzeramento?». **Usa l’IA inclusa** permette di riprendere subito il lavoro. Lo stesso avviso appare nella sezione IA della pagina di configurazione.

Il tuo modello resta il principale: l’IA inclusa lo sostituisce solo finché dura il limite e la dashboard mostra «Uso l’IA inclusa fino all’azzeramento del limite di ChatGPT, alle 18:30». Dopo l’azzeramento, il tuo modello riprende automaticamente. Quando l’utilizzo mensile incluso è esaurito, il lavoro resta in attesa come prima.

Quando hai esaurito l’IA inclusa per il mese e hai effettuato l’accesso anche a ChatGPT o Claude, quest’ultimo si occupa del lavoro fino al mese nuovo. In cima alla dashboard appare un messaggio, per esempio «L’utilizzo dell’IA inclusa è esaurito fino al 1 gennaio. Fino ad allora, ChatGPT si occupa del lavoro». Poi l’IA inclusa torna disponibile automaticamente. Una chiave API subentra solo se era già usata per il modello principale.

**Smetti di usare ChatGPT** interrompe questa modalità e la mantiene disattivata anche nei mesi successivi. Puoi riattivarla in **Impostazioni**, **Modello**.

Se non hai una tua IA o anche la tua ha raggiunto il limite, il lavoro resta in attesa. In cima alla dashboard appare un messaggio, per esempio «Limite di utilizzo dell’IA inclusa raggiunto. Si azzera il 1 gennaio».

## Con un modello di riserva

Se la tua Machine ha un modello di riserva associato a un altro piano o provider, questo subentra quando viene raggiunto un limite e il lavoro non resta in attesa. In cima alla dashboard appare «Limite di ChatGPT raggiunto, uso il modello di riserva». Se anche il modello di riserva smette di funzionare, il lavoro viene messo di nuovo in pausa.

Se il servizio IA di un’attività è sovraccarico o smette brevemente di rispondere, l’attività continua con un modello di riserva funzionante che hai configurato, anche se ha già iniziato a usare gli strumenti. Se non c’è un modello di riserva funzionante, resta in attesa e riprova per un massimo di sei ore. Le nuove attività continuano a partire con il modello che usi di solito.

## Cambia il modello principale

Il modello principale è quello che usa il resto di The Machine. Su una Machine ospitata, puoi cambiarlo dalla pagina di configurazione, in La tua IA, oppure con **Cambia metodo di accesso** in **IA**. Sul tuo computer, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) e la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
