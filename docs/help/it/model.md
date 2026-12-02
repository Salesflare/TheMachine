---
title: Modello
area: settings
summary: Quale modello IA risponde per te, quanto ragiona e quanta parte dei limiti del tuo piano ha usato.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 5c2289071402c44b
---
**Impostazioni**, **Modello** mostra quali modelli IA svolgono le attività e come hai effettuato l’accesso, per esempio con ChatGPT. Ogni riga indica a cosa serve il modello: **Lettura e attività**, **Bozze** oppure **Lettura, attività e bozze** quando un solo modello fa tutto.

## IA inclusa o il tuo modello

Se disponibile sul tuo account ospitato, **IA** ti permette di scegliere **Inclusa** o **Il tuo modello** e di cambiare scelta in qualsiasi momento. L’IA inclusa non richiede l’accesso e usa modelli più piccoli, adatti all’uso quotidiano: le bozze usano GPT-6.1 Terra, tutto il resto GPT-6 Luna. Il tuo modello usa i modelli più potenti del tuo piano. La barra mostra quanta parte dell’utilizzo incluso di questo mese è stata consumata e quando si azzera.

**Il tuo modello** usa il tuo accesso a ChatGPT, Claude o un altro servizio di IA. **Collega il tuo modello** apre la sezione La tua IA del tuo account, dove puoi effettuare l’accesso. Finché non colleghi un tuo modello, l’IA inclusa continua a funzionare. Quando esaurisci l’utilizzo incluso del mese, lì compare anche **Collega il tuo modello**.

Su una Machine ospitata con accesso a ChatGPT, il modello principale è GPT-6.2 Sol: risponde più velocemente di GPT-6.1 Sol allo stesso prezzo.

Quando The Machine rinnova automaticamente il tuo accesso a ChatGPT, la riga mostra **Accesso mantenuto da The Machine**. Il rinnovo avviene in anticipo, in un momento tranquillo, mai mentre è in corso un’attività. Se la riga indica che il rinnovo non è in esecuzione o continua a non riuscire, il tuo accesso funziona comunque e il team ne viene informato. Se ChatGPT ti disconnette, compare **Serve il tuo intervento**.

Su una Machine ospitata, l’accesso a Claude dura circa un anno. Con `claude auth login`, scade circa quattro settimane dopo aver effettuato l’accesso. Tre giorni prima della scadenza, compare **Serve il tuo intervento** e ricevi un’email. Quando l’accesso è scaduto, ricevi una notifica e l’email, se non l’hai già ricevuta. Finché non accedi di nuovo, le attività in background restano in attesa. **Accedi di nuovo** risolve il problema in un solo passaggio e le attività riprendono subito.

Un piano personale di ChatGPT o Claude può usare le tue chat per l’addestramento per impostazione predefinita: **Disattiva l’addestramento con i tuoi dati** apre questa impostazione sul sito del provider e **Fatto** nasconde la riga.

## Modello e ragionamento per le chat

In **Chat**, scegli il modello e il livello di ragionamento per le chat delle attività e l’Aiuto. Vedi solo i modelli e i livelli disponibili con il tuo accesso.

Più ragionamento aiuta a rispondere meglio alle domande difficili, ma richiede più tempo e consuma più quota del tuo piano. **Ragionamento ultra** usa modelli di supporto per le domande più difficili e consuma più quota. Una nuova Machine inizia con **Ragionamento basso**: offre buoni risultati consumando molta meno quota del tuo piano. Le modifiche si applicano dal messaggio successivo.

Per cambiare le impostazioni solo per una chat, tocca il modello o il livello di ragionamento sotto il campo del messaggio. Scegli di nuovo l’opzione delle Impostazioni per seguire le impostazioni generali.

I controlli, il tuo profilo e le bozze preparate in anticipo usano un modello dedicato.

## Limiti

Se il tuo piano prevede limiti di utilizzo, per esempio i limiti di 5 ore e settimanali di un piano ChatGPT o Claude, qui puoi vedere quanto hai usato e quando si azzera ciascun limite. La consultazione non consuma la quota del tuo piano.

## Spazio per le tue chat

Le attività in background lasciano spazio alle tue chat. Si fermano quando raggiungi circa il 65% del limite di 5 ore. I controlli dei nuovi messaggi continuano fino a circa il 90% del limite settimanale; le altre attività usano circa un settimo del limite settimanale al giorno. Un accesso senza limiti, come una chiave API, non si interrompe mai.

Le attività in background non vengono mai eseguite con GPT-6 Astra. Con un accesso a ChatGPT e una versione di OpenClaw precedente a 2026.11.10, usano GPT-6.1 Sol anche se il modello principale è GPT-6.2 Sol: in questo caso 6.2 non riutilizza le istruzioni memorizzate nella cache e quindi consuma più quota del tuo piano. Dalla versione 2026.11.10 di OpenClaw in poi, le attività in background usano di nuovo il modello principale. Le tue chat mantengono il modello che hai scelto.

Prima di un controllo, un modello più piccolo (GPT-6 Luna con ChatGPT, Haiku con Claude) mette da parte newsletter, promozioni e notifiche delle app che chiaramente non richiedono intervento, così i controlli consumano meno quota del tuo piano. Questi messaggi restano ricercabili. I messaggi di una persona, una fattura, un avviso di sicurezza o un codice di accesso vengono sempre controllati.

## Prima di raggiungere un limite

Se il tuo piano ChatGPT ha azzeramenti disponibili, Attività mostra una breve riga quando le attività in background rallentano: intorno al 65% del limite di 5 ore o al 90% del limite settimanale. Indica quanto hai usato e quanti azzeramenti restano. **Usa un azzeramento** azzera i limiti dopo la tua conferma. × nasconde la riga fino al successivo azzeramento del limite. Se non hai azzeramenti disponibili, non compare nulla.

Su una Machine ospitata, la tua Machine vede e usa gli azzeramenti quando Codex sulla tua Machine ha effettuato l’accesso allo stesso account ChatGPT. Fino ad allora, Attività e Impostazioni mostrano **Attiva i ripristini**. Si apre il passaggio di Codex nella pagina di configurazione, dove accedi con un codice, come per l’accesso a ChatGPT.

## Quando raggiungi un limite

Nella parte superiore del pannello di controllo viene indicato quale limite hai raggiunto e quando si azzera. Le attività restano in attesa e poi riprendono da dove si erano interrotte. Non perdi nulla. Se il tuo piano ChatGPT ha azzeramenti disponibili, **Usa un azzeramento** azzera i limiti. Su una Machine ospitata senza Codex connesso, **Attiva i ripristini** apre invece la pagina di configurazione. Altrimenti, **Vedi gli azzeramenti in ChatGPT** apre la pagina di ChatGPT.

Se raggiungi un limite prima della prima consultazione, Attività lo indica e la prima consultazione parte da sola quando il limite si azzera. Se l’account associato a una chiave API ha esaurito i crediti, aggiungine presso il provider. La prima consultazione partirà da sola entro pochi minuti.

## Con un modello di riserva

Se la tua Machine ha un modello di riserva associato a un altro piano o provider, subentra quando raggiungi un limite e le attività non restano in attesa. Nella parte superiore del pannello di controllo compare «Limite ChatGPT raggiunto, in uso il modello di riserva». Se il modello di riserva smette di funzionare, le pause riprendono.

## Cambiare il modello principale

Il modello principale è quello usato dal resto di The Machine. Su una Machine ospitata, puoi cambiarlo nella pagina di configurazione, in La tua IA, oppure con **Cambia metodo di accesso** sotto **IA**. Sul tuo computer, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) e la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
