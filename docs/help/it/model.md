---
title: Modello
area: settings
summary: Quale modello di IA risponde per te, quanto ragiona e quanto del tuo piano ha già usato.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 7bedea13f4bd5d01
---
In **Impostazioni**, **Modello** puoi vedere quali modelli di IA svolgono il tuo lavoro e come hai effettuato l’accesso, per esempio con ChatGPT. La riga di ogni modello indica a cosa serve: **Lettura e attività**, **Bozze** oppure **Lettura, attività e bozze** se un solo modello si occupa di tutto.

Le IA con cui chatti, come Claude o ChatGPT collegato alla tua Machine, sono separate: aggiungerne, cambiarne o rimuoverne una non modifica nulla qui. Consulta [Passa a un’altra IA o aggiungine una](ai-connections.md#switch-or-add-an-ai).

## IA inclusa o il tuo modello

Se disponibile per il tuo account ospitato, **IA** ti permette di scegliere **Inclusa** oppure **Il tuo modello** e di cambiare scelta in qualsiasi momento. L’IA inclusa non richiede l’accesso e usa modelli più piccoli, adatti all’uso quotidiano: le bozze usano GPT-6.1 Terra, tutto il resto GPT-6 Luna. Il tuo modello usa i modelli più potenti del tuo piano. Mentre usi l’IA inclusa, una barra mostra quanto hai consumato questo mese e quando si azzera.

La barra risulta piena quando ciò che resta del mese non basta per la richiesta successiva.

Con l’IA inclusa vengono preparate in anticipo meno attività, con un ritmo che evita di esaurire il limite mensile.

**Il tuo modello** usa l’accesso a ChatGPT, Claude o un’altra IA. **Collega il tuo modello** apre la sezione La tua IA del tuo account, dove puoi accedere. Finché non colleghi un tuo modello, **IA** lo indica e l’IA inclusa continua a funzionare. Quando hai esaurito l’utilizzo mensile incluso e non hai ancora una tua IA, vedrai anche **Collega il tuo modello**.

Passare all’IA inclusa dopo aver raggiunto il limite del tuo piano ti permette di riprendere subito a lavorare: i limiti del tuo piano non si applicano all’IA inclusa.

Il tuo modello subentra solo dopo aver risposto a un messaggio di prova. Se non risponde, l’IA inclusa continua a funzionare e **IA** spiega il motivo, per esempio «La tua IA non ha risposto in tempo» o «Hai raggiunto il limite di utilizzo della tua IA». **Riprova** prova di nuovo a usare il tuo modello.

Se una Machine ospitata non ha un’IA funzionante, per esempio perché l’accesso a ChatGPT o Claude non è stato completato, in cima alla sezione **Attività** viene mostrato un avviso: **Accedi di nuovo** apre la sezione La tua IA, mentre **Usa l’IA inclusa** ti permette di riprendere il lavoro con un solo tocco.

Su una Machine ospitata con accesso a ChatGPT, il modello principale è GPT-6.2 Sol: risponde più velocemente di GPT-6.1 Sol allo stesso prezzo.

Se termina il tuo accesso a ChatGPT, vedrai **Serve il tuo intervento**. Durante l’orario di lavoro, la tua Machine ti avvisa una volta anche con una notifica sul telefono, su Telegram e via email, in base alle tue impostazioni. Se dopo tre giorni non hai ancora effettuato l’accesso, riceverai un’altra email con il numero di messaggi in attesa. **Accedi di nuovo** per riprendere il lavoro in background. Lo stesso avviso vale anche per gli accessi ad altri modelli.

Se The Machine rinnova automaticamente il tuo accesso a ChatGPT, la riga mostra **Accesso mantenuto da The Machine**. Il rinnovo avviene in anticipo, in un momento tranquillo, mai mentre è in corso un’attività. Se la riga indica che il rinnovo non è attivo o continua a non riuscire, il tuo accesso funziona comunque e il team ne viene informato.

Su una Machine ospitata, l’accesso a Claude dura circa un anno. Con `claude auth login`, termina circa quattro settimane dopo l’accesso. Tre giorni prima, vedrai **Serve il tuo intervento** e riceverai un’email. Quando l’accesso termina, riceverai una notifica e, se non è già stata inviata, anche l’email. Il lavoro in background resta in attesa finché non accedi di nuovo. **Accedi di nuovo** risolve il problema in un passaggio e il lavoro riprende subito.

Un piano personale ChatGPT o Claude potrebbe usare le tue chat per l’addestramento per impostazione predefinita: **Disattiva l’addestramento con i tuoi dati** apre l’impostazione sul sito del provider, mentre **Fatto** nasconde la riga.

## Vai direttamente a ChatGPT

Su un computer di tua proprietà, la tua Machine può mostrare **Continua con ChatGPT** in **Impostazioni**, **Modello** (per ora disattivato, `chatgpt_own_sign_in` in config.json). Le tue richieste vengono inviate direttamente a ChatGPT, così ottieni risposte più rapidamente: risposte, domande in Cerca e Aiuto e modifiche alle bozze. Come prima, il loro utilizzo rientra nei limiti del tuo piano ChatGPT.

La tua domanda e i messaggi necessari per rispondere vengono inviati a OpenAI. Le domande di una persona della tua famiglia non usano mai questo accesso.

L’accesso avviene sulla pagina di ChatGPT. Nell’app di The Machine sul telefono o sul computer, e sul computer su cui è in esecuzione la tua Machine, l’accesso viene completato automaticamente. In un altro browser, alla fine devi copiare un indirizzo: dopo aver confermato, si apre una pagina che non si carica. Copia il suo indirizzo e incollalo in **Impostazioni**, **Modello**.

La tua Machine conserva l’accesso solo sul proprio computer. Una volta effettuato l’accesso, puoi visualizzarlo e uscire da qualsiasi dispositivo.

Per usare un piano ChatGPT Business serve prima modificare un’impostazione: un amministratore globale deve aprire [questa pagina](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) e impostare **Usa il piano ChatGPT** su **Consentito**. Fino ad allora, ChatGPT segnala che la tua organizzazione limita l’accesso. Non sei l’amministratore? **Copia una nota per loro** contiene il testo da inviare. Poi premi di nuovo **Continua con ChatGPT**.

Una volta effettuato l’accesso, **Anche per il lavoro che svolge da sola** è una seconda opzione, disattivata finché non la attivi: vale per le revisioni, i briefing e le bozze che prepara. Anche i messaggi per queste attività vengono inviati a OpenAI.

**Gestisci l’utilizzo** apre le impostazioni di ChatGPT, dove puoi vedere cosa hanno usato le tue app e impostare un limite per ciascuna. Quando compare **Limite di utilizzo raggiunto**, le risposte restano in attesa finché ChatGPT non è di nuovo disponibile.

**Esci** termina la sessione su ChatGPT e sul tuo computer. Gli altri accessi a ChatGPT restano invariati.

## Modello e ragionamento per le chat

In **Chat**, scegli il modello e il livello di ragionamento per le chat delle tue attività e per Aiuto. Vedrai solo i modelli e i livelli disponibili con il tuo accesso.

Quando esce una versione più recente di un modello già presente nell’elenco, la tua Machine può aggiungerla al selettore. Controlla ogni giorno e dopo un aggiornamento o un nuovo accesso. Il modello che stai usando resta selezionato e quelli che rimuovi non vengono aggiunti di nuovo. L’IA inclusa usa modelli separati.

Più ragionamento migliora le risposte alle domande difficili, ma richiede più tempo e consuma una parte maggiore del tuo piano. **Ragionamento ultra** coinvolge altri modelli per le domande più difficili e consuma più risorse. Una nuova Machine parte da **Ragionamento basso**: offre buoni risultati consumando molto meno del tuo piano. La modifica si applica dal messaggio successivo.

Per modificarlo solo in una chat, tocca il modello o il livello di ragionamento sotto la casella del messaggio. Scegli di nuovo l’opzione delle Impostazioni per usare le impostazioni generali.

Le verifiche, il tuo profilo e le bozze preparate in anticipo continuano a usare il proprio modello.

## Limiti

Se il tuo piano ha limiti di utilizzo, come i limiti di 5 ore e settimanali di un piano ChatGPT o Claude, puoi vedere quanto è stato usato e quando si azzera ciascun limite. Consultare questa pagina non consuma il tuo piano.

## Spazio per le tue chat

Il lavoro in background lascia spazio alle tue chat. Si mette in pausa quando raggiunge circa il 65% del limite di 5 ore. Le verifiche dei nuovi messaggi continuano fino a circa il 90% del limite settimanale; il resto del lavoro usa circa un settimo del limite settimanale al giorno. Un accesso senza limiti, come una chiave API, non viene mai messo in pausa.

Se GPT Astra è il tuo modello principale, il lavoro in background usa il modello Sol idoneo più recente nel tuo elenco, dello stesso provider. Se nell’elenco non c’è un modello Sol, la tua Machine ne aggiunge uno quando ne trova uno idoneo. Fino ad allora, o se rimuovi l’unico Sol disponibile, il lavoro in background continua a usare il modello principale. Astra non viene usato come modello di riserva per il lavoro in background. Le tue chat continuano a usare il modello che hai scelto.

Con un accesso a ChatGPT e una versione di OpenClaw precedente alla 2026.11.10, quando è consentito il lavoro in background usa GPT-6.1 Sol al posto di GPT-6.2 Sol. In quella versione, GPT-6.2 Sol non riutilizza le istruzioni salvate nella cache e consuma quindi più risorse del tuo piano.

Prima di una verifica, un modello più piccolo (GPT-6 Luna con ChatGPT, Haiku con Claude) mette da parte newsletter, promozioni e avvisi delle app che chiaramente non richiedono interventi, così le verifiche consumano meno risorse del tuo piano. Questi messaggi restano ricercabili. I messaggi scritti da una persona, le bollette, gli avvisi di sicurezza e i codici di accesso vengono sempre verificati.

## Prima di raggiungere un limite

Se il tuo piano ChatGPT ha azzeramenti disponibili, in Attività compare un breve avviso quando il lavoro in background rallenta: intorno al 65% del limite di 5 ore o al 90% del limite settimanale. L’avviso indica quanto hai usato e quanti azzeramenti restano. **Usa un azzeramento** riavvia i limiti dopo la tua conferma. × nasconde l’avviso fino al successivo azzeramento del limite. Se non hai azzeramenti, non compare nulla.

Su una Machine ospitata, la tua Machine rileva e usa gli azzeramenti quando Codex sulla tua Machine è collegato allo stesso account ChatGPT. Fino ad allora, Attività e Impostazioni mostrano **Attiva i ripristini**. Si apre il passaggio Codex nella pagina di configurazione, dove accedi con un codice, come per l’accesso a ChatGPT.

## Quando raggiungi un limite

In cima al pannello di controllo viene indicato quale limite è stato raggiunto e quando si azzera. Il lavoro resta in attesa e poi riprende da dove si era interrotto. Non perdi nulla. Se il tuo piano ChatGPT ha azzeramenti disponibili, **Usa un azzeramento** riavvia i limiti. Se una Machine ospitata non ha Codex collegato, **Attiva i ripristini** apre invece la pagina di configurazione. Negli altri casi, **Vedi gli azzeramenti in ChatGPT** apre la pagina di ChatGPT.

Se raggiungi il limite prima del primo controllo, Attività te lo segnala e il primo controllo si avvia automaticamente quando il limite si azzera. Se l’account associato a una chiave API non ha più crediti, aggiungine altri presso il provider: il primo controllo si avvierà automaticamente entro pochi minuti. Una chiave API senza limiti di utilizzo consultabili, come una chiave Gemini gratuita, viene considerata limitata se il provider continua a rifiutarla: in questo caso, il lavoro resta in attesa per mezz’ora tra un tentativo e l’altro.

I limiti delle chiavi gratuite sono troppo bassi per la tua Machine e aspettare non risolve il problema. Quando una chiave gratuita, o una chiave Gemini che non supera un breve test, raggiunge il limite, **Serve il tuo intervento** mostra «La tua chiave IA continua a raggiungere i limiti, come succede con le chiavi gratuite». Usa una chiave con la fatturazione attiva. Su una Machine ospitata, **Scegli la tua IA** apre la sezione La tua IA e **Usa l’IA inclusa** ti permette di passare all’IA inclusa con un solo tocco.

Se la tua IA non risponde in tempo al breve test o è ancora in fase di avvio, Attività mostra «La tua IA non ha ancora risposto. Ci riproverà tra qualche minuto». Non devi fare nulla: il test verrà ripetuto automaticamente.

Se il provider della tua IA rifiuta la chiave API o il pagamento prima del primo controllo, per esempio perché la chiave è stata eliminata, il primo controllo resta in attesa. **Serve il tuo intervento** mostra «La tua chiave API non funziona più. Verifica i crediti, aggiungi una nuova chiave o usa un’altra IA».

Su una Machine ospitata, **Scegli la tua IA** apre la sezione La tua IA, dove puoi incollare una nuova chiave, mentre **Usa l’IA inclusa** ti permette di passare all’IA inclusa con un solo tocco. Quando la nuova chiave supera un breve test, il primo controllo si avvia automaticamente.

Per gli altri limiti, quando viene raggiunto un limite, una Machine ospitata che offre l’IA inclusa chiede: «Hai raggiunto il limite di ChatGPT. Vuoi continuare con l’IA inclusa fino al suo azzeramento?». **Usa l’IA inclusa** ti permette di riprendere subito il lavoro. Lo stesso avviso compare nel passaggio IA della pagina di configurazione.

Il tuo modello resta quello principale: l’IA inclusa lo sostituisce solo finché dura il limite e il pannello di controllo mostra «Stai usando l’IA inclusa fino all’azzeramento del tuo limite ChatGPT alle 18:30». Dopo l’azzeramento, il tuo modello riprende a funzionare automaticamente. Quando esaurisci l’utilizzo mensile incluso, il limite torna ad applicarsi come prima.

Quando l’IA inclusa è esaurita per il mese e hai effettuato l’accesso anche a ChatGPT o Claude, sarà quest’ultimo a svolgere il lavoro fino al mese successivo. In cima al pannello di controllo compare un avviso, per esempio «Hai esaurito l’IA inclusa fino al 1 gen. Fino ad allora, ChatGPT svolgerà il lavoro». Poi l’IA inclusa torna disponibile automaticamente. Una chiave API subentra solo se era già usata per il modello principale.

**Interrompi l’uso di ChatGPT** disattiva questa opzione anche per i mesi successivi. Puoi riattivarla in Impostazioni, **Modello**.

Se non hai una tua IA o anche la tua IA ha raggiunto il limite, il lavoro resta in attesa. In cima al pannello di controllo compare un avviso, per esempio «Limite di utilizzo dell’IA inclusa raggiunto. Si azzera il 1 gen».

## Con un modello di riserva

Se la tua Machine ha un modello di riserva associato a un altro piano o provider, questo subentra quando raggiungi un limite e il lavoro non resta in attesa. In cima al pannello di controllo compare «Limite di ChatGPT raggiunto, in uso il modello di riserva». Se il modello di riserva smette di funzionare, le pause riprendono.

Se il servizio IA di un’attività è sovraccarico o smette temporaneamente di rispondere, l’attività prosegue con un modello di riserva funzionante che hai configurato, anche se ha già iniziato a usare degli strumenti. Se non c’è un modello di riserva funzionante, l’attività resta in attesa e riprova per un massimo di sei ore. Le nuove attività continuano ad avviarsi con il modello che usi di solito.

## Cambia il modello principale

Il modello principale è quello usato dal resto di The Machine. Su una Machine ospitata, puoi cambiarlo nella pagina di configurazione, sotto La tua IA, oppure con **Cambia metodo di accesso** in **IA**. Sul tuo computer, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) e la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
