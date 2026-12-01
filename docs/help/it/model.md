---
title: Modello
area: settings
summary: Quale modello di IA risponde, quanto ragiona e quanto ha usato dei limiti del tuo piano.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py
order: 5
translated: b1f7b648785beeff
---
In **Impostazioni**, **Modello** mostra quale modello di IA svolge il **Lavoro in background** e come hai effettuato l’accesso, ad esempio con ChatGPT.

Su una Machine ospitata con un accesso a ChatGPT, il modello principale è GPT-6.2 Sol: risponde più velocemente di GPT-6.1 Sol allo stesso prezzo.

Quando The Machine rinnova automaticamente il tuo accesso a ChatGPT, compare la dicitura **Accesso mantenuto da The Machine**. Il rinnovo avviene in anticipo, in un momento tranquillo, mai mentre è in corso un’attività. Se compare un messaggio che indica che il rinnovo non è attivo o continua a non riuscire, il tuo accesso funziona comunque e il team ne viene informato. Se ChatGPT ti disconnette, compare **Serve il tuo intervento**.

Su una Machine ospitata, un accesso a Claude dura circa un anno. Con `claude auth login`, scade circa quattro settimane dopo aver effettuato l’accesso. Tre giorni prima della scadenza, compare **Serve il tuo intervento** e ricevi un’email. Alla scadenza, ricevi una notifica e, se non è già stata inviata, anche l’email. Le attività in background restano in attesa finché non accedi di nuovo. **Accedi di nuovo** risolve il problema in un passaggio e le attività riprendono subito.

Per impostazione predefinita, un piano personale ChatGPT o Claude potrebbe usare le tue chat per l’addestramento: **Disattiva l’addestramento con i tuoi dati** apre questa impostazione sul sito del provider, mentre **Fatto** nasconde la dicitura.

## Modello e ragionamento per le chat

In **Chat**, scegli il modello e il livello di ragionamento per le chat delle tue attività e per l’Aiuto. Vedrai solo i modelli e i livelli disponibili con il tuo accesso.

Più ragionamento aiuta a rispondere meglio alle domande difficili, ma è più lento e usa una parte maggiore del tuo piano. **Ragionamento ultra** usa assistenti aggiuntivi per le domande più difficili e consuma di più. Una nuova Machine inizia con **Ragionamento basso**: offre buoni risultati usando molto meno del tuo piano. Le modifiche si applicano dal messaggio successivo.

Per cambiarlo solo in una chat, tocca il modello o il livello di ragionamento sotto la casella del messaggio. Seleziona di nuovo l’opzione di Impostazioni per seguire le impostazioni.

I controlli, il tuo profilo e le bozze preparate in anticipo usano un modello diverso.

## Limiti

Se il tuo piano prevede limiti di utilizzo, come i limiti di 5 ore e settimanali di un piano ChatGPT o Claude, puoi vedere quanto ne hai usato e quando si azzera ciascun limite. Consultare queste informazioni non consuma il tuo piano.

## Spazio per le tue chat

Il lavoro in background lascia spazio alle tue chat. Si mette in pausa quando raggiunge circa il 65% del limite di 5 ore. I controlli dei nuovi messaggi continuano fino a circa il 90% del limite settimanale; le altre attività usano circa un settimo del limite settimanale al giorno. Un accesso senza limiti, come una chiave API, non si mette mai in pausa.

Il lavoro in background non usa mai GPT-6 Astra. Con un accesso a ChatGPT e una versione di OpenClaw precedente alla 2026.11.10, usa GPT-6.1 Sol anche quando il modello principale è GPT-6.2 Sol: in questo caso, la versione 6.2 non riutilizza le istruzioni memorizzate nella cache e consuma quindi una parte maggiore del tuo piano. Dalla versione 2026.11.10 di OpenClaw, il lavoro in background torna a usare il modello principale. Le tue chat continuano a usare il modello che hai scelto.

Prima di un controllo, un modello leggero (GPT-6 Luna con ChatGPT, Haiku con Claude) mette da parte newsletter, promozioni e notifiche delle app che chiaramente non richiedono interventi, così i controlli consumano meno del tuo piano. Questi messaggi restano ricercabili. I messaggi scritti da una persona, le bollette, gli avvisi di sicurezza e i codici di accesso vengono sempre controllati.

## Prima di raggiungere un limite

Se hai ancora azzeramenti disponibili nel tuo piano ChatGPT, in Attività compare una breve dicitura quando il lavoro in background rallenta: intorno al 65% del limite di 5 ore o al 90% di quello settimanale. La dicitura indica quanto è stato usato e quanti azzeramenti restano. **Usa un azzeramento** azzera i limiti dopo la tua conferma. × nasconde la dicitura fino al successivo azzeramento del limite. Se non hai azzeramenti disponibili, non compare nulla.

Su una Machine ospitata, la tua Machine rileva e usa gli azzeramenti quando Codex sulla tua Machine ha effettuato l’accesso allo stesso account ChatGPT. Fino ad allora, in Attività e in Impostazioni compare **Attiva i ripristini**. Si apre la sezione Codex della pagina di configurazione, dove accedi con un codice, come per l’accesso a ChatGPT.

## Quando si raggiunge un limite

Nella parte superiore della dashboard compare il limite raggiunto e il momento in cui si azzera. Le attività restano in attesa, poi riprendono da dove si erano interrotte. Non si perde nulla. Se il tuo piano ChatGPT include azzeramenti, **Usa un azzeramento** azzera i limiti. Su una Machine ospitata senza accesso a Codex, **Attiva i ripristini** apre invece la pagina di configurazione. Altrimenti, **Vedi gli azzeramenti in ChatGPT** apre la pagina di ChatGPT.

Se il limite viene raggiunto prima del tuo primo controllo, in Attività compare un avviso e il primo controllo parte automaticamente quando il limite si azzera. Se l’account associato a una chiave API ha esaurito i crediti, aggiungine tramite il provider. Il primo controllo partirà automaticamente entro pochi minuti.

## Con un modello di riserva

Se la tua Machine ha un modello di riserva associato a un altro piano o provider, subentra quando viene raggiunto un limite e le attività non restano in attesa. Nella parte superiore della dashboard compare «Limite ChatGPT raggiunto, uso il modello di riserva». Se il modello di riserva smette di funzionare, le pause riprendono.

## Cambiare il modello principale

Il modello principale è quello usato dal resto di The Machine. Su una Machine ospitata, puoi cambiarlo nella pagina di configurazione, alla voce La tua IA. Sul tuo computer, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) e la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
