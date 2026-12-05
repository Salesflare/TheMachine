---
title: Modello
area: settings
summary: Quale modello di IA ti risponde, quanto ragiona e quanta parte dei limiti del tuo piano ha usato.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 6e7088e0ae28dd37
---
In **Impostazioni**, **Modello** mostra quali modelli di IA svolgono le tue attività e con quale account hai effettuato l’accesso, per esempio a ChatGPT. La riga di ogni modello indica a cosa serve: **Lettura e attività**, **Bozze** oppure **Lettura, attività e bozze**, se un solo modello fa tutto.

## IA inclusa o il tuo modello

Se disponibile con il tuo account ospitato, **IA** ti permette di scegliere **Inclusa** o **Il tuo modello** e di cambiare scelta quando vuoi. L’IA inclusa non richiede l’accesso e usa modelli più piccoli, adatti all’uso quotidiano: per le bozze usa GPT-6.1 Terra, per tutto il resto GPT-6 Luna. Il tuo modello usa i modelli più potenti del tuo piano. La barra mostra quanta parte dell’uso incluso di questo mese hai consumato e quando si azzera.

Con l’IA inclusa, vengono preparate in anticipo meno attività, distribuite nel tempo per non esaurire l’uso mensile.

**Il tuo modello** usa il tuo account ChatGPT, Claude o un altro servizio di IA. **Collega il tuo modello** apre la sezione La tua IA nel tuo account, dove puoi accedere. Finché non colleghi un tuo modello, l’IA inclusa continua a funzionare. Quando esaurisci l’uso incluso del mese, trovi lì anche **Collega il tuo modello**. Passare all’IA inclusa dopo aver raggiunto il limite del tuo piano ti permette di continuare subito: i limiti del tuo piano non si applicano all’IA inclusa.

Su una Machine ospitata con accesso a ChatGPT, il modello principale è GPT-6.2 Sol: risponde più velocemente di GPT-6.1 Sol allo stesso prezzo.

Quando The Machine rinnova automaticamente il tuo accesso a ChatGPT, la riga mostra **Accesso mantenuto da The Machine**. Il rinnovo avviene in anticipo, in un momento tranquillo, mai mentre è in corso un’attività. Se la riga indica che il rinnovo non è attivo o continua a non riuscire, il tuo accesso funziona comunque e il team ne viene informato. Se ChatGPT ti disconnette, la riga mostra **Serve il tuo intervento**.

Su una Machine ospitata, l’accesso a Claude dura circa un anno. Con `claude auth login`, termina circa quattro settimane dopo aver effettuato l’accesso. Tre giorni prima, la riga mostra **Serve il tuo intervento** e ricevi un’email. Alla scadenza, ricevi una notifica e anche quell’email, se non ti è ancora arrivata. Fino a quando non accedi di nuovo, le attività in background restano in attesa. **Accedi di nuovo** risolve il problema in un solo passaggio e le attività ripartono subito.

Un piano personale di ChatGPT o Claude potrebbe usare le tue chat per addestrare i modelli per impostazione predefinita: **Disattiva l’addestramento con i tuoi dati** apre questa impostazione presso il provider e **Fatto** nasconde la riga.

## Modello e ragionamento nelle chat

In **Chat**, scegli il modello e il livello di ragionamento per le chat delle tue attività e per l’Aiuto. Vedrai solo i modelli e i livelli disponibili con il tuo accesso.

Un livello di ragionamento più alto dà risposte migliori alle domande difficili, ma è più lento e consuma più risorse del tuo piano. **Ragionamento ultra** usa assistenti per affrontare le domande più difficili e consuma più risorse di tutti. Una nuova Machine inizia con **Ragionamento basso**: offre buoni risultati consumando molte meno risorse del tuo piano. Le modifiche si applicano dal messaggio successivo.

Per cambiare le impostazioni di una sola chat, tocca il modello o il livello di ragionamento sotto la casella del messaggio. Seleziona di nuovo l’opzione delle Impostazioni per seguire le Impostazioni.

I controlli, il tuo profilo e le bozze preparate in anticipo usano un modello a parte.

## Limiti

Se il tuo piano ha limiti di utilizzo, come i limiti di 5 ore e settimanali di un piano ChatGPT o Claude, vedrai quanto ne hai usato e quando si azzera ciascun limite. Consultare i contenuti non consuma il tuo piano.

## Spazio per le tue chat

Le attività in background lasciano spazio alle tue chat. Si fermano quando raggiungi circa il 65% del limite di 5 ore. I controlli dei nuovi messaggi continuano fino a circa il 90% del limite settimanale; le altre attività usano ogni giorno circa un settimo del limite settimanale. Un accesso senza limiti, per esempio con una chiave API, non viene mai sospeso.

Le attività in background non vengono mai eseguite con GPT-6 Astra. Se accedi a ChatGPT e usi una versione di OpenClaw precedente alla 2026.11.10, vengono eseguite con GPT-6.1 Sol anche quando il tuo modello principale è GPT-6.2 Sol: in questo caso, la versione 6.2 non riutilizza le istruzioni memorizzate nella cache e consuma più risorse del tuo piano. Dalla versione OpenClaw 2026.11.10 in poi, le attività in background tornano a usare il tuo modello principale. Le tue chat continuano a usare il modello che hai scelto.

Prima di un controllo, un modello più piccolo (GPT-6 Luna con ChatGPT, Haiku con Claude) mette da parte newsletter, promozioni e notifiche delle app che chiaramente non richiedono interventi, così i controlli consumano meno risorse del tuo piano. Questi contenuti restano ricercabili. I messaggi scritti da una persona, le bollette, gli avvisi di sicurezza e i codici di accesso vengono sempre controllati.

## Prima di raggiungere un limite

Se il tuo piano ChatGPT ha ancora degli azzeramenti disponibili, in Attività compare una breve notifica quando il lavoro in background rallenta: intorno al 65% del limite di 5 ore o al 90% del limite settimanale. La notifica indica quanto hai usato e quanti azzeramenti restano. **Usa un azzeramento** azzera i limiti dopo la tua conferma. × nasconde la notifica fino al prossimo azzeramento del limite. Se non hai azzeramenti disponibili, non compare nulla.

Su una Machine ospitata, la tua Machine rileva e usa gli azzeramenti quando Codex sulla tua Machine ha effettuato l’accesso allo stesso account ChatGPT. Fino ad allora, in Attività e in Impostazioni compare **Attiva i ripristini**. Si apre il passaggio Codex della pagina di configurazione, dove accedi con un codice, come per l’accesso a ChatGPT.

## Quando raggiungi un limite

In cima alla dashboard compare il limite raggiunto e quando si azzera. Le attività restano in attesa e poi riprendono da dove si erano interrotte. Non perdi nulla. Se il tuo piano ChatGPT ha degli azzeramenti disponibili, **Usa un azzeramento** azzera i limiti. Su una Machine ospitata senza accesso a Codex, **Attiva i ripristini** apre invece la pagina di configurazione. Negli altri casi, **Vedi gli azzeramenti in ChatGPT** apre la pagina di ChatGPT.

Se raggiungi il limite prima della prima consultazione, in Attività compare un avviso e la prima consultazione si avvia automaticamente quando il limite si azzera. Se l’account associato a una chiave API ha esaurito i crediti, aggiungine presso il provider: la prima consultazione si avvia automaticamente entro pochi minuti.

Quando raggiungi un limite su una Machine ospitata che offre l’IA inclusa, compare una domanda: «Hai raggiunto il limite di ChatGPT. Vuoi continuare con l’IA inclusa fino al ripristino?» **Usa l’IA inclusa** ti permette di continuare subito. La stessa domanda compare anche nella sezione IA della pagina di configurazione.

Il tuo modello resta quello principale: l’IA inclusa lo sostituisce solo fino alla fine del limite e la dashboard indica «Uso l’IA inclusa fino al ripristino del limite di ChatGPT alle 18:30». Dopo l’azzeramento, il tuo modello riprende automaticamente il suo posto. Quando esaurisci l’uso incluso del mese, il limite ti costringe di nuovo ad aspettare.

## Con un modello di riserva

Se la tua Machine ha un modello di riserva associato a un altro piano o provider, subentra quando raggiungi un limite e le attività non restano in attesa. In cima alla dashboard compare «Limite di ChatGPT raggiunto, uso il modello di riserva». Se il modello di riserva smette di funzionare, riprendono le pause.

## Cambiare il modello principale

Il modello principale è quello che usa il resto della Machine. Su una Machine ospitata, cambialo nella pagina di configurazione, in La tua IA, oppure con **Cambia metodo di accesso** sotto **IA**. Sul tuo computer, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) e la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
