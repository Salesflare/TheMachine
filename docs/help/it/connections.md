---
title: Connessioni
area: connections
summary: Tutte le tue fonti in un unico posto: controlla come funzionano, aggiungine una o disconnettila.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 8e318965ad361eb8
---
## Come funzionano

La scheda **Connessioni** mostra le tue fonti divise per tipo, con **Accessi** e **Controlli** sotto una linea. Sul telefono, tocca un tipo per aprirlo e **Connessioni** per tornare indietro. Si apre per primo il tipo che contiene una fonte che richiede il tuo intervento. Ogni fonte è una riga: mostra come funziona (Connessa, In attesa della prima sincronizzazione, Riconnessione automatica o Serve il tuo aiuto) e cosa ha ricevuto di recente. Toccala per aprire la scheda e **Dettagli**.

Una sincronizzazione non riuscita, compensata da una successiva, viene mostrata in grigio. Viene segnalato come problema solo l’ultimo tentativo, se non è riuscito, con l’indicazione di quando verrà riprovato.

Un connettore creato dalla tua Machine aspetta almeno un minuto tra le normali letture. Può leggere più spesso quando ha più dati da acquisire, poi torna al ritmo consueto se diverse letture non trovano niente di nuovo. Se il codice smette di funzionare, per esempio dopo un aggiornamento, si ferma solo quel connettore. Nella sua scheda compare **Il codice va aggiornato**: chiedi a The Machine in chat di correggerlo e riprenderà a leggere da solo.

I conteggi mostrano tutto quello che ha acquisito, compresa la [cronologia](history.md), quello che è arrivato nelle ultime 24 ore e gli elementi da controllare. Per un calendario, il conteggio indica gli eventi.

Ogni fonte prende il nome del suo account, come lo chiama il servizio: il tuo indirizzo, un profilo X, uno spazio di lavoro Slack o la persona a cui appartiene l’account Signal o Telegram. Sotto il nome compare prima **Lavoro** o **Personale**, poi l’indirizzo o il nome utente, se non è già indicato nel nome. Se ci sono due fonti dello stesso tipo con lo stesso nome, viene indicato anche l’elemento che le distingue, come Slack o X, oppure l’indirizzo dello spazio di lavoro.

Ogni fonte spiega anche in una riga cosa acquisisce e, se può eseguire azioni, specifica che lo fa solo dopo che premi **Invia** o dai l’approvazione.

## Aggiungere una fonte

Apri un tipo (**Email**, **Calendario**, **Chat**, **Riunioni**, **Documenti e file**, **Clienti**, **Progetti e attività**, **Codice**, **Altro**) e scegli una fonte sotto **Aggiungine un altro**, oppure sotto l’elenco se non ne hai ancora collegate. In fondo trovi le opzioni generiche: **Altra email** sotto Email, **Link del calendario (ICS)** e **Altro calendario** sotto Calendario. Exchange Server acquisisce le riunioni, quindi si trova sotto Calendario.

Ogni tipo mostra solo le proprie fonti. Su una Machine ospitata, sotto **Email** trovi anche **Collega Google**, **Collega Microsoft** e **Collega un’altra email**. In fondo a ogni tipo trovi **Ti manca una fonte? Chiedila.** Quando il modulo di una fonte è aperto, vengono mostrati solo il modulo e **Indietro**.

**Suggerito per te** compare in cima a **Connessioni** quando la tua Machine rileva un motivo per suggerire una fonte. Il motivo è descritto in una riga: email da Stripe, riunioni Zoom nel calendario, messaggi con link a Google Docs o una configurazione non completata. La fonte resta anche nel suo gruppo, contrassegnata come **Suggerito**. Questi dati vengono conteggiati sulla tua Machine, non escono da lì. Una fonte già collegata non viene mai suggerita.

Microsoft Teams compare due volte: sotto **Chat** per le chat e sotto **Riunioni** come **Riunioni Teams** per gli appunti delle riunioni. Entrambe usano lo stesso accesso Microsoft, quindi collegandone una colleghi anche l’altra.

Nell’elenco, una fonte già collegata è contrassegnata come tale e mostra il suo account. Selezionala per aggiungerne un’altra accanto: il modulo lo specifica e include un link a quella che hai già.

Inserisci i dati richiesti, come una chiave o un indirizzo, scegli **Lavoro** con il nome dell’azienda oppure **Personale**. Per email e calendari, la scelta viene chiesta solo se l’indirizzo non basta a determinarla. Poi premi **Collega**. Per un sito come LinkedIn o X, si apre la pagina di accesso nel browser della tua Machine e la procedura continua da sola quando hai effettuato l’accesso. GitHub, WhatsApp e Codex mostrano un codice da inserire, mentre le chat Telegram e Signal mostrano un codice QR da scansionare.

Se l’accesso a LinkedIn si blocca, scegli **Usa il browser della tua Machine** per riprendere da dove eri rimasto.

**Annulla** interrompe la procedura. Se l’hai lasciata a metà, riapri **Connessioni** da qualsiasi dispositivo: la procedura riprenderà dallo stesso passaggio. Una volta collegata la fonte, la tua Machine inizia subito a leggerla e mostra l’esito della prima sincronizzazione.

Su una Machine ospitata, le fonti con un proprio accesso si collegano direttamente qui: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Scegli **Lavoro** o **Personale** e premi il pulsante di accesso, per esempio **Accedi con Google**. Tornerai a questo modulo, che mostra l’esito della procedura. Qui vengono mostrati anche i codici per GitHub, WhatsApp, Codex, le chat Telegram e il tuo telefono Android.

Se LinkedIn o X è ancora in attesa che tu acceda, l’altra connessione continua a mostrare il proprio codice o risultato. Premi **Indietro** da quel modulo per riprendere l’accesso in attesa. Se provi ad aggiungere un’altra fonte che esegue la configurazione sulla tua Machine, ti verrà chiesto di completare o interrompere la procedura in attesa.

Sul tuo computer, le stesse fonti richiedono un solo accesso dopo aver associato la tua Machine al tuo account: la prima volta premi **Abbina questa Machine**. Alcune offrono anche un altro metodo, come un’app o una chiave personali.

**Riconnetti** sulla fonte apre lo stesso modulo, come **Riconnetti** e **Completalo** in **Serve il tuo intervento**. Sul tuo computer, `assistant connect` esegue la stessa operazione nel terminale.

## Lavoro o personale

Ogni fonte è considerata di lavoro, per un’azienda che indichi, oppure personale. Puoi cambiare questa impostazione in **Dettagli**: il menu mostra le tue aziende, **Personale** e **Lavoro, un’altra azienda…**. **Dedotta** indica che la tua Machine ha scelto l’opzione in base all’indirizzo. Le attività di lavoro aspettano i tuoi giorni lavorativi.

Per email e calendari Google e Microsoft, l’impostazione viene dedotta dall’indirizzo, quando è possibile: un provider di posta come Gmail o Outlook.com indica un account personale, mentre il dominio del tuo team indica un account di lavoro. Se l’indirizzo contiene il nome di un’azienda che hai già collegato per lavoro, per esempio acme.io insieme ad acme.com, viene associato a quell’azienda.

Altrimenti, la domanda compare una volta, subito dopo l’accesso. **Cambia** ti permette di scegliere l’opzione. Se in seguito le email indicano l’altra opzione, l’attività **Sfrutta al meglio The Machine** ti chiede una volta se vuoi cambiarla.

## Autorizzazioni

Una fonte può acquisire dati, che diventano attività, eseguire azioni per le tue attività, come leggere un documento, inviare, rispondere o modificare qualcosa dopo la tua approvazione, oppure fare entrambe le cose. In **Dettagli** trovi un interruttore per ciascuna autorizzazione, descritto con le parole usate dalla fonte:

- Email: **Leggere le email** e **Inviare email previa approvazione**.
- Google Calendar: **Leggere gli eventi** e **Aggiungere e modificare eventi previa approvazione**.
- Chat: **Inviare messaggi previa approvazione**. Intercom: **Inviare risposte previa approvazione**.
- Docs e Notion: **Leggere commenti e condivisioni** (Notion: **Leggi pagine e commenti**) e **Aprire documenti e apportare modifiche previa approvazione** (Notion: **Aprire pagine e apportare modifiche previa approvazione**).
- Linear: **Leggere le segnalazioni** e **Aggiungere e aggiornare segnalazioni previa approvazione**.
- Todoist, TickTick, Microsoft To Do e Google Tasks: **Aggiungere e chiudere compiti**.
- Obsidian: **Modificare note previa approvazione**.

Una delle autorizzazioni resta sempre attiva. Per disattivarle entrambe, disconnetti la fonte. Le chat, le app per le attività e Obsidian hanno solo il secondo interruttore: i dati che acquisiscono vengono sempre importati.

Se disattivi il primo interruttore, la fonte non si sincronizza. Se disattivi il secondo, la tua Machine non legge, crea bozze o modifica più nulla con quella fonte. In Obsidian, **Modificare note previa approvazione** è disattivata finché non la attivi.

## Rimuovere una fonte

Apri la fonte, vai in **Dettagli** e premi **Disconnetti**. La fonte smette di essere letta. I dati già acquisiti restano.

Su una Machine ospitata, Google Meet, Google Tasks, Slack, Zoom, Stripe e Salesforce richiedono uno o due minuti per disconnettersi. Per un account Google o Microsoft condiviso da più connessioni, compare **Disconnetti ↗**: apre la pagina di configurazione. Per Google Docs, Microsoft OneDrive, Teams e To Do compare **Rimuovi ↗**, che apre la relativa riga nella pagina.

**Disconnesso di recente** elenca gli account Google, Microsoft, Zoom, Slack, Stripe e Salesforce rimossi negli ultimi 30 giorni, con la data. Finché il servizio non conferma la rimozione, viene mostrato lo stato In attesa e la procedura continua a essere riprovata. Un account Google compare una sola volta, anche se Google Meet o Docs avevano un proprio accesso. Ogni account compare sotto il proprio tipo: un account Google o Microsoft sotto **Email**, Slack sotto **Chat**.

## Accessi salvati

Per i siti come LinkedIn o X, seleziona **Salva per la prossima volta** quando accedi. Gli accessi vengono elencati in **Accessi**. Se un sito disconnette la tua Machine, puoi accedere di nuovo con un tocco. Le password restano cifrate sulla tua Machine. **Dimentica** rimuove un accesso.

Un sito può avere più account, per esempio **Lavoro** e **Personale**. **Salva come** propone inizialmente l’opzione associata all’attività; **Altro nome…** ti permette di scegliere un nome. Un’attività accede con l’account più adatto. Se non è chiaro quale usare, una finestra di dialogo te lo chiede una volta e memorizza la scelta per quell’attività.

In **Accessi**, ogni sito compare una volta, con i relativi account sotto: il nome utente e un menu con la categoria. Puoi cambiarla in qualsiasi momento. Gli accessi salvati prima che fossero disponibili gli account mostrano **Lavoro o personale?** finché non ne scegli una. Se cambi la categoria di un accesso, l’attività che lo usava ti chiede di selezionarlo di nuovo.

**Importa** permette di importare gli accessi da un gestore di password. Scegline uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: la pagina di esportazione si apre nel browser della tua Machine, direttamente nella finestra di dialogo, come succede con **Fallo** per un’attività. Accedi alla pagina e la tua Machine prosegue con l’esportazione. Una riga indica cosa devi ancora fare, per esempio inserire la password principale. LastPass invia un link per confermare l’esportazione: la tua Machine avvia la procedura una volta e apre il link quando l’email arriva in una casella collegata entro 10 minuti. In caso contrario, ti chiede di confermare e ripetere l’esportazione. Sul telefono, la schermata si ingrandisce sul campo in cui inserire i dati. Se la pagina non corrisponde a quanto previsto, vengono mostrate le istruzioni per completare la procedura manualmente. La tua Machine recupera il file, lo legge una volta e lo elimina.
- **1Password**: esporta un CSV dall’app 1Password su un computer e seleziona il file. Se `op` di 1Password ha una sessione attiva sulla tua Machine, gli accessi vengono importati da lì (lo stesso vale per `lpass` di LastPass).
- **Da un file esportato**: un CSV di 1Password, LastPass, Bitwarden o Chrome. Eliminalo una volta terminata l’operazione.

Seleziona poi gli accessi da conservare. La tua Machine non accede mai al tuo gestore di password, non inserisce né legge la password principale e non mostra la pagina all’assistente: la password la inserisci tu direttamente nella pagina.

Un accesso salvato viene usato solo con il suo indirizzo web: lo stesso sito, `https` e la stessa porta. Non viene usato con un indirizzo simile né con un altro sottodominio.

## Controlli

**Controlli** mostra come la tua Machine legge i dati in arrivo: i controlli recenti e cosa ha trovato ciascuno. Vedi [Niente attività nuove](reviews-paused.md).

Ogni connessione ha un articolo dedicato in questa sezione, che spiega cosa legge e cosa può inviare.
