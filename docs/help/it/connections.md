---
title: Connessioni
area: connections
summary: Le tue fonti in un unico posto: controlla come funzionano, aggiungine una o disconnettila.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 4487bbfae48b07fc
---
## Come funzionano

La scheda **Connessioni** mostra le tue fonti per tipo, con **Accessi** e **Controlli** sotto una linea. Sul telefono, tocca un tipo per aprirlo e **Connessioni** per tornare indietro. Si apre per prima la categoria che contiene una fonte che richiede il tuo intervento. Ogni fonte è una riga con il suo stato (Connessa, In attesa della prima sincronizzazione, Riconnessione automatica o Serve il tuo intervento) e quello che è arrivato di recente. Tocca la riga per aprire la scheda della fonte e **Dettagli**.

Una sincronizzazione non riuscita, poi recuperata da una successiva, viene mostrata in grigio. Solo un errore che è ancora il più recente viene segnalato come problema, insieme al momento del prossimo tentativo.

I conteggi mostrano tutto quello che la fonte ha importato, compresa la sua [cronologia](history.md), quello che è arrivato nelle ultime 24 ore e quello che non è ancora stato controllato. Per un calendario, il conteggio riguarda gli eventi.

Ogni fonte prende il nome dal suo account, così come lo mostra il servizio: il tuo indirizzo, un profilo X, un’area di lavoro Slack o la persona a cui appartiene l’account Signal o Telegram. Sotto il nome trovi prima **Lavoro** o **Personale**, poi l’indirizzo o il nome utente, se il nome non lo indica già. Se ci sono due fonti dello stesso tipo con lo stesso nome, viene indicato anche l’elemento che le distingue, come Slack o X, oppure l’indirizzo dell’area di lavoro.

Ogni fonte indica anche, in una riga, cosa importa e, se può eseguire azioni, che lo farà solo dopo che avrai premuto **Invia** o dato l’OK.

## Aggiungere una fonte

Apri un tipo (**Email**, **Calendario**, **Chat**, **Riunioni**, **Documenti e file**, **Clienti**, **Progetti e attività**, **Codice**, **Altro**) e scegli una fonte sotto **Aggiungine un altro**, oppure in fondo all’elenco se non ne hai ancora collegata nessuna. Per ultima trovi una voce generica: **Altra email** sotto Email, **Link del calendario (ICS)** e **Altro calendario** sotto Calendario. Exchange Server importa le riunioni, quindi si trova sotto Calendario.

Ogni tipo mostra solo le fonti pertinenti. Su una Machine ospitata, **Email** include anche **Collega Google**, **Collega Microsoft** e **Collega un’altra email**. In fondo a ogni tipo trovi **Ti manca una fonte? Chiedila.** Quando il modulo di una fonte è aperto, vengono mostrati solo il modulo e **Indietro**.

Quando la tua Machine rileva un motivo per aggiungere una fonte, in cima a **Connessioni** compare **Suggerito per te**, con una breve spiegazione: email di Stripe, riunioni Zoom nel calendario, messaggi con link a Google Docs o una configurazione non completata. La fonte resta anche nel suo gruppo, contrassegnata come **Suggerito**. Questi dati vengono conteggiati sulla tua Machine e non escono da lì. Una fonte già collegata non viene mai suggerita.

Microsoft Teams compare due volte: sotto **Chat** per le chat e sotto **Riunioni** come **Riunioni Teams** per le note delle riunioni. Entrambe usano lo stesso accesso Microsoft, quindi collegandone una si collega anche l’altra.

Nell’elenco, le fonti già collegate sono contrassegnate come tali e mostrano il relativo account. Selezionane una per aggiungerne un’altra accanto: il modulo lo specifica e include un link a quella che hai già collegato.

Inserisci i dati richiesti, come una chiave o un indirizzo, scegli **Lavoro** e l’azienda oppure **Personale**. Per email e calendari, la scelta viene richiesta solo se non è possibile dedurla dall’indirizzo. Poi premi **Collega**. Per siti come LinkedIn o X, si apre la pagina di accesso nel browser della tua Machine e la procedura prosegue da sola dopo l’accesso. GitHub, WhatsApp e Codex mostrano un codice da inserire; per le chat di Telegram e Signal, invece, mostrano un codice QR da scansionare.

**Annulla** interrompe l’aggiunta. Se sei uscito prima di completarla, riapri **Connessioni** da qualsiasi dispositivo: la procedura riprenderà dallo stesso passaggio. Una volta collegata, la tua Machine inizia subito a leggere la fonte e mostra l’andamento della prima sincronizzazione.

Su una Machine ospitata, le fonti con un accesso proprio permettono di accedere direttamente da qui: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Scegli **Lavoro** o **Personale** e premi il pulsante di accesso, per esempio **Accedi con Google**. Tornerai al modulo, che mostra l’esito. Qui vengono mostrati anche i codici di GitHub, WhatsApp, Codex, le chat di Telegram e il tuo telefono Android.

Sul tuo computer, le stesse fonti permettono di accedere una volta abbinata la tua Machine al tuo account: la prima volta, premi **Abbina questa Machine**. Alcune fonti offrono anche un altro metodo, come un’app personale o una chiave.

**Riconnetti**, su una fonte o in **Serve il tuo intervento**, apre lo stesso modulo. Sul tuo computer, `assistant connect` fa la stessa cosa da un terminale.

## Lavoro o personale

Ogni fonte è contrassegnata come lavoro, per un’azienda che indichi, oppure come personale. Puoi cambiarlo da **Dettagli**: il menu mostra le tue aziende, **Personale** e **Lavoro, un’altra azienda…**. **Dedotto** significa che la tua Machine ha scelto in base all’indirizzo. Le attività di lavoro aspettano i tuoi giorni lavorativi.

Per email e calendari Google e Microsoft, la scelta viene dedotta dall’indirizzo quando è chiaro: un provider email come Gmail o Outlook.com indica un account personale, mentre il dominio del tuo team indica un account di lavoro. Altrimenti, ti viene chiesto una volta sola, subito dopo l’accesso. **Cambia** ti permette di impostare la scelta manualmente. Se in seguito le email indicano l’altra opzione, l’attività **Sfrutta al meglio The Machine** ti chiederà una volta se vuoi cambiarla.

## Funzionalità

Una fonte può importare segnali, che diventano attività, eseguire azioni per le tue attività, come leggere un documento o inviare, rispondere o modificare qualcosa dopo il tuo OK, oppure fare entrambe le cose. Se può fare entrambe le cose, in **Dettagli** trovi un interruttore per ciascuna: **Raccoglie segnali** e **Può fare cose**. Uno dei due deve restare attivo. Per disattivarli entrambi, disconnetti la fonte. Un’app di chat, Todoist, Microsoft To Do, Google Tasks e Obsidian hanno solo **Può fare cose**.

Se disattivi **Raccoglie segnali**, la fonte non si sincronizza. Se disattivi **Può fare cose**, la tua Machine non legge, crea bozze o modifica nulla tramite quella fonte. Per Obsidian, **Può fare cose** è disattivato finché non lo attivi.

## Rimuovere una fonte

Apri la fonte, poi **Dettagli** e **Disconnetti**. La tua Machine smette di leggerla, ma conserva quello che ha già importato. Su una Machine ospitata, per le fonti il cui accesso è gestito dalla pagina di configurazione, come Google, Microsoft, Google Meet, Slack, Zoom, Stripe e Salesforce, compare **Disconnetti ↗**, che apre la pagina di configurazione.

**Disconnesso di recente** mostra gli account Google, Microsoft, Zoom, Slack, Stripe e Salesforce che hai rimosso negli ultimi 30 giorni, insieme alla data. Finché il servizio non conferma la rimozione, viene mostrato lo stato In attesa e la Machine continua a riprovare. Un account Google compare una sola volta, anche se Google Meet o Docs aveva un proprio accesso. Ogni account compare sotto il proprio tipo: un account Google o Microsoft sotto **Email**, Slack sotto **Chat**.

## Accessi salvati

Per accedere a siti come LinkedIn o X, seleziona **Salva per la prossima volta**. Gli account salvati compaiono in **Accessi** e, quando un sito disconnette la tua Machine, puoi farla accedere di nuovo con un solo tocco. Le password restano criptate sulla tua Machine. **Dimentica** rimuove un accesso.

Un sito può avere più account, per esempio **Lavoro** e **Personale**. **Salva come** propone come opzione iniziale quella usata dall’attività, mentre **Altro nome…** ti permette di scegliere un nome. Un’attività accede con l’account adatto. Se non è chiaro quale usare, la finestra di dialogo ti chiede una volta quale scegliere e lo ricorda per quell’attività.

In **Accessi** ogni sito compare una volta, con i relativi account sotto: il nome utente e un menu con la categoria. Puoi cambiarla in qualsiasi momento da lì. Gli accessi salvati prima che fossero disponibili gli account mostrano **Lavoro o personale?** finché non ne scegli uno. Dopo aver cambiato la categoria, l’attività che usava quell’accesso ti chiederà di sceglierlo di nuovo.

**Importa** aggiunge gli accessi da un gestore di password. Scegline uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: la pagina di esportazione si apre nel browser della tua Machine ed è visibile direttamente nella finestra di dialogo, come quando esegui **Fallo** per un’attività. Accedi alla pagina e la tua Machine prosegue fino all’esportazione. Una riga ti indica cosa devi fare, per esempio inserire la password principale. LastPass invia un link per confermare l’esportazione: la tua Machine avvia la procedura una volta, poi apre il link da sola se l’email arriva in una casella collegata entro 10 minuti. Altrimenti, ti chiede di confermare ed esportare di nuovo. Sul telefono, la visualizzazione si ingrandisce sulla casella in cui inserire il testo. Se la pagina non è come previsto, vengono mostrati i passaggi da completare manualmente. La tua Machine recupera il file, lo legge una volta e lo elimina.
- **1Password**: esporta un CSV dall’app 1Password su un computer, poi seleziona il file. Se `op` di 1Password è collegato alla tua Machine, la Machine importa i dati da lì (lo stesso vale per `lpass` di LastPass).
- **Da un file esportato**: un CSV di 1Password, LastPass, Bitwarden o Chrome. Eliminalo quando hai finito.

Poi seleziona gli accessi da conservare. La tua Machine non accede mai al tuo gestore di password per te, non digita né legge la password principale e non mostra la pagina all’assistente: inserisci tu la password nella pagina.

Un accesso salvato viene usato solo per il suo indirizzo web: lo stesso sito, `https` e la stessa porta. Non viene usato per un indirizzo simile o per un altro sottodominio.

## Controlli

**Controlli** mostra come la tua Machine legge i dati in arrivo: i controlli recenti e quello che ha trovato. Vedi [Niente attività nuove](reviews-paused.md).

Ogni connessione ha una pagina dedicata in questa sezione, con i dati che legge e quelli che può inviare.
