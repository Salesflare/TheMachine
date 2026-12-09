---
title: Modello
area: settings
summary: Quale modello di IA risponde per te, quanto ragiona e quanta parte dei limiti del tuo piano ha usato.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 192cfa6041a3aa67
---
In **Impostazioni**, **Modello** mostra quali modelli di IA svolgono le tue attività e come hai effettuato l’accesso, per esempio con ChatGPT. La riga di ogni modello indica per cosa viene usato: **Lettura e attività**, **Bozze** oppure **Lettura, attività e bozze** se un solo modello fa tutto.

## IA inclusa o il tuo modello

Se il tuo account ospitato lo consente, **IA** ti permette di scegliere **Inclusa** o **Il tuo modello** e di passare dall’una all’altro in qualsiasi momento. L’IA inclusa non richiede l’accesso e usa modelli più piccoli, adatti alle attività quotidiane: le bozze usano GPT-6.1 Terra, tutto il resto GPT-6 Luna. Il tuo modello usa i modelli più potenti del tuo piano. Mentre è in uso l’IA inclusa, una barra mostra quanta parte dell’utilizzo mensile hai consumato e quando si azzera.

Con l’IA inclusa, vengono preparate in anticipo meno attività, con un ritmo che non esaurisce mai il limite mensile.

**Il tuo modello** usa il tuo account ChatGPT, Claude o di un altro servizio di IA. **Collega il tuo modello** apre la sezione La tua IA del tuo account, dove puoi accedere. Finché non colleghi un tuo modello, l’IA inclusa continua a funzionare. Quando esaurisci l’utilizzo mensile incluso, compare anche **Collega il tuo modello**. Se passi all’IA inclusa dopo aver raggiunto il limite del tuo piano, puoi continuare subito: i limiti del tuo piano non si applicano all’IA inclusa.

Il tuo modello subentra solo dopo aver risposto a un messaggio di prova. Se non risponde, l’IA inclusa continua a funzionare e **IA** spiega il motivo, per esempio: «La tua IA non ha risposto in tempo» oppure «Hai raggiunto il limite di utilizzo della tua IA». **Riprova** prova a usare di nuovo il tuo modello.

Se una Machine ospitata non ha un’IA funzionante, per esempio perché l’accesso a ChatGPT o Claude non è stato completato, lo indica sotto **Serve il tuo intervento**: **Accedi di nuovo** apre la sezione La tua IA e **Usa l’IA inclusa** ti permette di riprendere a lavorare con un solo tocco.

Su una Machine ospitata con accesso a ChatGPT, il modello principale è GPT-6.2 Sol: risponde più velocemente di GPT-6.1 Sol allo stesso prezzo.

Quando The Machine rinnova automaticamente il tuo accesso a ChatGPT, la riga indica **Accesso mantenuto da The Machine**. Il rinnovo avviene in anticipo, in un momento di inattività, mai mentre è in corso un’attività. Se la riga indica che il rinnovo non è attivo o continua a non riuscire, il tuo accesso funziona comunque e il team ne viene informato. Se ChatGPT ti disconnette, **Serve il tuo intervento** te lo segnala.

Su una Machine ospitata, l’accesso a Claude dura circa un anno. Con `claude auth login`, termina circa quattro settimane dopo aver effettuato l’accesso. Tre giorni prima della scadenza, **Serve il tuo intervento** te lo segnala e ricevi un’email. Alla scadenza ricevi una notifica e, se non ti era ancora arrivata, anche l’email. Finché non accedi di nuovo, le attività in background restano in attesa. **Accedi di nuovo** risolve il problema in un passaggio e le attività riprendono subito.

Un piano personale di ChatGPT o Claude potrebbe usare le tue chat per l’addestramento per impostazione predefinita: **Disattiva l’addestramento con i tuoi dati** apre la relativa impostazione del servizio e **Fatto** nasconde la riga.

## Modello e ragionamento per le chat

In **Chat**, scegli il modello e il livello di ragionamento per le chat delle tue attività e per l’Aiuto. Vengono mostrati solo i modelli e i livelli disponibili con il tuo accesso.

Un ragionamento più approfondito aiuta a rispondere meglio alle domande difficili, ma è più lento e usa una parte maggiore del tuo piano. **Ragionamento ultra** usa modelli di supporto per le domande più difficili e consuma di più. Una nuova Machine inizia con **Ragionamento basso**: offre buoni risultati consumando molto meno del tuo piano. Le modifiche si applicano dal messaggio successivo.

Per cambiare le impostazioni di una sola chat, tocca il modello o il livello di ragionamento sotto la casella del messaggio. Scegli di nuovo l’opzione delle Impostazioni per usare le impostazioni predefinite.

Le verifiche, il tuo profilo e le bozze preparate in anticipo usano un modello diverso.

## Limiti

Se il tuo piano prevede limiti di utilizzo, come i limiti di 5 ore e settimanali dei piani ChatGPT o Claude, viene mostrato quanto ne hai usato e quando si azzera ciascun limite. La sola consultazione non consuma il tuo piano.

## Spazio per le tue chat

Le attività in background lasciano spazio alle tue chat. Si fermano quando raggiungi circa il 65% del limite di 5 ore. Le verifiche dei nuovi messaggi continuano fino a circa il 90% del limite settimanale; le altre attività usano circa un settimo del limite settimanale al giorno. Un accesso senza limiti, per esempio tramite chiave API, non viene mai messo in pausa.

Le attività in background non vengono mai eseguite su GPT-6 Astra. Con un accesso a ChatGPT e una versione di OpenClaw precedente a 2026.11.10, usano GPT-6.1 Sol, anche se il modello principale è GPT-6.2 Sol: in questo caso 6.2 non riutilizza le istruzioni memorizzate nella cache e consuma quindi una parte maggiore del tuo piano. Dalla versione 2026.11.10 di OpenClaw in poi, le attività in background usano di nuovo il modello principale. Le tue chat continuano a usare il modello che hai scelto.

Prima di una verifica, un modello più piccolo (GPT-6 Luna con ChatGPT, Haiku con Claude) mette da parte newsletter, promozioni e notifiche delle app che chiaramente non richiedono intervento, così le verifiche consumano meno del tuo piano. Questi messaggi restano consultabili nella ricerca. I messaggi di una persona, una bolletta, un avviso di sicurezza o un codice di accesso vengono sempre controllati.

## Prima di raggiungere un limite

Se il tuo piano ChatGPT ha azzeramenti disponibili, in Attività compare una breve nota quando le attività in background rallentano: intorno al 65% del limite di 5 ore o al 90% del limite settimanale. La nota indica quanto hai usato e quanti azzeramenti ti restano. **Usa un azzeramento** riavvia i limiti dopo la tua conferma. × nasconde la nota finché il limite non si azzera. Se non hai azzeramenti disponibili, non compare nulla.

Su una Machine ospitata, la tua Machine vede e usa gli azzeramenti quando Codex sulla tua Machine ha effettuato l’accesso allo stesso account ChatGPT. Fino ad allora, in Attività e in Impostazioni compare **Attiva i ripristini**. Apre il passaggio Codex della pagina di configurazione, dove accedi con un codice, come per l’accesso a ChatGPT.

## Quando raggiungi un limite

In cima alla dashboard viene indicato quale limite hai raggiunto e quando si azzera. Le attività restano in attesa e poi riprendono da dove si erano interrotte. Non perdi nulla. Se il tuo piano ChatGPT ha azzeramenti disponibili, **Usa un azzeramento** riavvia i limiti. Su una Machine ospitata senza Codex connesso, **Attiva i ripristini** apre invece la pagina di configurazione. In caso contrario, **Vedi gli azzeramenti in ChatGPT** apre la pagina di ChatGPT.

Se raggiungi il limite prima del primo controllo, Attività te lo segnala e il primo controllo inizia automaticamente quando il limite si azzera. Se l’account associato a una chiave API ha esaurito i crediti, aggiungine altri tramite il tuo provider: il primo controllo inizierà automaticamente entro pochi minuti. Una chiave API senza limiti di utilizzo consultabili, come una chiave Gemini gratuita, viene considerata soggetta a limiti se il provider continua a rifiutarla: in tal caso, le attività aspettano mezz’ora tra un tentativo e l’altro.

Quando raggiungi il limite, una Machine ospitata che offre l’IA inclusa ti chiede una volta: «Hai raggiunto il limite di ChatGPT. Vuoi continuare con l’IA inclusa fino al ripristino?» **Usa l’IA inclusa** ti permette di continuare subito. La stessa nota compare nel passaggio IA della pagina di configurazione.

Il tuo modello resta quello principale: l’IA inclusa lo sostituisce solo finché dura il limite e la dashboard indica «Uso l’IA inclusa fino al ripristino del tuo limite ChatGPT alle 18:30». Dopo il ripristino, il tuo modello torna in uso automaticamente. Quando esaurisci l’utilizzo mensile incluso, il limite torna a sospendere le attività come prima.

## Con un modello di riserva

Se la tua Machine ha un modello di riserva associato a un altro piano o provider, subentra quando raggiungi un limite e le attività non restano in attesa. In cima alla dashboard compare «Limite ChatGPT raggiunto, uso il modello di riserva». Se il modello di riserva smette di funzionare, le pause riprendono.

## Cambiare il modello principale

Il modello principale è quello usato dal resto di The Machine. Su una Machine ospitata, puoi cambiarlo nella pagina di configurazione, in La tua IA, oppure con **Cambia metodo di accesso** sotto **IA**. Sul tuo computer, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) e la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
