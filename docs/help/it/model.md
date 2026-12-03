---
title: Modello
area: settings
summary: Quale modello IA risponde per te, quanto ragiona e quanto ha consumato dei limiti del tuo piano.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: f04021c2e028f26a
---
**Impostazioni**, **Modello** mostra quali modelli IA svolgono il tuo lavoro e come hai effettuato l’accesso, per esempio con ChatGPT. La riga di ogni modello indica a cosa serve: **Lettura e attività**, **Bozze** oppure **Lettura, attività e bozze** se un solo modello si occupa di tutto.

## IA inclusa o il tuo modello

Se disponibile per il tuo account ospitato, **IA** ti permette di scegliere tra **Inclusa** e **Il tuo modello**, e di passare da una all’altro in qualsiasi momento. L’IA inclusa non richiede l’accesso e usa modelli più piccoli, adatti alle attività di tutti i giorni: le bozze usano GPT-6.1 Terra, tutto il resto GPT-6 Luna. Il tuo modello usa i modelli più potenti del tuo piano. La barra mostra quanta parte dell’utilizzo incluso del mese è stata consumata e quando si azzera.

**Il tuo modello** usa il tuo accesso a ChatGPT, Claude o un’altra IA. **Collega il tuo modello** apre la sezione La tua IA nel tuo account, dove puoi accedere. Finché non colleghi un modello tuo, l’IA inclusa continua a funzionare. Quando hai esaurito l’utilizzo incluso del mese, vedrai anche **Collega il tuo modello**. Passando all’IA inclusa dopo aver raggiunto il limite del tuo piano, puoi continuare a lavorare subito: i limiti del tuo piano non si applicano all’IA inclusa.

Su una Machine ospitata con accesso a ChatGPT, il modello principale è GPT-6.2 Sol: risponde più velocemente di GPT-6.1 Sol allo stesso prezzo.

Quando The Machine rinnova automaticamente il tuo accesso a ChatGPT, la riga mostra **Accesso mantenuto da The Machine**. Il rinnovo avviene in anticipo, in un momento tranquillo, mai mentre è in corso un’attività. Se la riga indica che il rinnovo non è in corso o continua a non riuscire, il tuo accesso funziona comunque e il team ne viene informato. Se ChatGPT ti disconnette, te lo segnala **Serve il tuo intervento**.

Su una Machine ospitata, l’accesso a Claude dura circa un anno. Con `claude auth login`, termina circa quattro settimane dopo l’accesso. Tre giorni prima, te lo segnala **Serve il tuo intervento** e ricevi un’email. Alla scadenza, ricevi una notifica e, se non l’hai già ricevuta, anche quell’email. Finché non accedi di nuovo, le attività in background restano in attesa. **Accedi di nuovo** risolve il problema in un solo passaggio e le attività riprendono subito.

Un piano personale ChatGPT o Claude potrebbe usare le tue chat per addestrare i modelli per impostazione predefinita: **Disattiva l’addestramento con i tuoi dati** apre l’impostazione sul sito del provider e **Fatto** nasconde la riga.

## Modello e ragionamento per le chat

In **Chat**, scegli il modello e il livello di ragionamento per le chat delle attività e per l’assistenza. Vedrai solo i modelli e i livelli disponibili con il tuo accesso.

Più ragionamento aiuta a rispondere meglio alle domande difficili, ma richiede più tempo e consuma più risorse del piano. **Ragionamento ultra** usa assistenti aggiuntivi per le domande più difficili e consuma più risorse. Una nuova Machine inizia con **Ragionamento basso**: offre buoni risultati consumando molte meno risorse del piano. Le modifiche si applicano dal messaggio successivo.

Per cambiare l’impostazione in una sola chat, tocca il modello o il livello di ragionamento sotto la casella del messaggio. Seleziona di nuovo l’opzione Impostazioni per usare le impostazioni generali.

I controlli, il tuo profilo e le bozze preparate in anticipo usano un modello dedicato.

## Limiti

Se il tuo piano ha limiti di utilizzo, come i limiti di 5 ore e settimanali di un piano ChatGPT o Claude, puoi vedere quanto è stato utilizzato e quando si azzera ciascun limite. Consultare queste informazioni non consuma il tuo piano.

## Spazio per le tue chat

Le attività in background lasciano spazio alle tue chat. Si interrompono quando raggiungi circa il 65% del limite di 5 ore. I controlli dei nuovi messaggi continuano fino a circa il 90% del limite settimanale; le altre attività consumano ogni giorno circa un settimo del limite settimanale. Un accesso senza limiti, come una chiave API, non viene mai messo in pausa.

Le attività in background non usano mai GPT-6 Astra. Con un accesso a ChatGPT e una versione di OpenClaw precedente alla 2026.11.10, usano GPT-6.1 Sol, anche se il modello principale è GPT-6.2 Sol: in questo caso, GPT-6.2 non riutilizza le istruzioni memorizzate nella cache e consuma più risorse del piano. Dalla versione 2026.11.10 di OpenClaw, le attività in background tornano a usare il modello principale. Le tue chat continuano a usare il modello che hai scelto.

Prima di un controllo, un modello più piccolo (GPT-6 Luna con ChatGPT, Haiku con Claude) mette da parte newsletter, promozioni e notifiche delle app che chiaramente non richiedono attenzione, così i controlli consumano meno risorse del piano. Questi messaggi restano ricercabili. I messaggi scritti da una persona, una bolletta, un avviso di sicurezza o un codice di accesso vengono sempre controllati.

## Prima di raggiungere un limite

Se hai ancora azzeramenti disponibili per il tuo piano ChatGPT, in Attività compare un breve messaggio quando le attività in background rallentano: intorno al 65% del limite di 5 ore o al 90% del limite settimanale. Il messaggio indica quanto è stato utilizzato e quanti azzeramenti restano. **Usa un azzeramento** reimposta i limiti dopo la tua conferma. × nasconde il messaggio fino al successivo azzeramento del limite. Se non hai azzeramenti disponibili, non compare nulla.

Su una Machine ospitata, la tua Machine vede e usa gli azzeramenti quando Codex sulla tua Machine ha effettuato l’accesso allo stesso account ChatGPT. Fino ad allora, Attività e Impostazioni mostrano **Attiva i ripristini**. Si apre il passaggio di Codex nella pagina di configurazione, dove accedi con un codice, come per l’accesso a ChatGPT.

## Quando raggiungi un limite

Nella parte superiore della dashboard trovi il limite raggiunto e quando si azzera. Le attività restano in attesa e poi riprendono da dove si erano interrotte. Non perdi nulla. Se il tuo piano ChatGPT include azzeramenti, **Usa un azzeramento** reimposta i limiti. Se hai una Machine ospitata senza accesso a Codex, **Attiva i ripristini** apre la pagina di configurazione. Altrimenti, **Vedi gli azzeramenti in ChatGPT** apre la pagina di ChatGPT.

Se raggiungi il limite prima del primo controllo, Attività te lo segnala e il primo controllo parte automaticamente quando il limite si azzera. Se l’account associato a una chiave API ha esaurito i crediti, aggiungine presso il tuo provider: il primo controllo parte automaticamente entro pochi minuti.

Durante la configurazione, fino a quando non hai le prime attività, una Machine ospitata che offre l’IA inclusa ti chiede, al raggiungimento del limite: «Hai raggiunto il limite di ChatGPT. Vuoi continuare con l’IA inclusa fino all’azzeramento?» **Usa l’IA inclusa** ti permette di continuare subito la configurazione. Lo stesso messaggio compare anche nel passaggio IA della pagina di configurazione.

Il tuo modello resta quello principale: l’IA inclusa lo sostituisce solo mentre dura il limite e la dashboard indica «Stai usando l’IA inclusa fino all’azzeramento del limite di ChatGPT alle 18:30». Quando il limite si azzera, il tuo modello torna a essere usato automaticamente. Se hai esaurito l’utilizzo incluso del mese, il limite resta in attesa come prima.

## Con un modello di riserva

Se la tua Machine ha un modello di riserva associato a un altro piano o provider, subentra quando raggiungi un limite e le attività non restano in attesa. Nella parte superiore della dashboard compare «Limite di ChatGPT raggiunto, in uso il modello di riserva». Se il modello di riserva smette di funzionare, le pause riprendono.

## Cambiare il modello principale

Il modello principale è quello usato dal resto di The Machine. Su una Machine ospitata, puoi cambiarlo nella pagina di configurazione, in La tua IA, oppure con **Cambia metodo di accesso** sotto **IA**. Sul tuo computer, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) e la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
