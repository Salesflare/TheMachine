---
title: Connessioni
area: connections
summary: Tutte le tue fonti in un unico posto: controlla come funzionano, aggiungine una o disconnettine una.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: b2b3c51a78abf999
---
## Come funzionano

La scheda **Connessioni** mostra le tue fonti per tipo, con **Accessi** e **Controlli** sotto una linea. Sul telefono, tocca un tipo per aprirlo e **Connessioni** per tornare indietro. Si apre per prima la categoria con una fonte che richiede il tuo intervento. Ogni fonte è una riga con il suo stato (connessa, in attesa della prima sincronizzazione, riconnessione automatica o serve il tuo aiuto) e le ultime informazioni ricevute. Tocca la riga per aprire la scheda della fonte e i **Dettagli**.

Una sincronizzazione non riuscita, recuperata da quella successiva, viene mostrata in grigio. Solo un errore ancora recente viene mostrato come problema, con l’indicazione di quando verrà riprovata la sincronizzazione.

Un connettore creato dalla tua Machine aspetta almeno un minuto tra le normali letture. Può leggere più rapidamente quando ha più dati da importare, poi torna alla velocità abituale se diverse letture non trovano niente di nuovo. Se il codice smette di funzionare, per esempio dopo un aggiornamento, si blocca solo quel connettore. La sua scheda mostra **Il codice va aggiornato**. Chiedi a The Machine in chat di correggerlo e riprenderà a leggere automaticamente.

I conteggi mostrano tutto ciò che ha importato, compresa la [cronologia](history.md), quello che è arrivato nelle ultime 24 ore e ciò che non è ancora stato controllato. Per i calendari, viene conteggiato il numero di eventi.

Ogni fonte prende il nome del suo account, come lo chiama il servizio: il tuo indirizzo, un profilo X, uno spazio di lavoro Slack o la persona a cui appartiene Signal o Telegram. Sotto il nome trovi prima **Lavoro** o **Personale**, poi l’indirizzo o il nome utente, se non sono già indicati nel nome. Se due fonti dello stesso tipo hanno lo stesso nome, viene indicato anche il dato che le distingue, come Slack o X, oppure l’indirizzo dello spazio di lavoro.

Ogni fonte spiega inoltre in una riga cosa importa e, se può eseguire azioni, specifica che lo fa solo dopo che premi **Invia** o dai l’approvazione.

## Aggiungi una fonte

Apri un tipo (**Email**, **Calendario**, **Chat**, **Riunioni**, **Documenti e file**, **Clienti**, **Progetti e attività**, **Codice**, **Statistiche**, **Altro**) e scegli una fonte sotto **Aggiungine un altro**, oppure sotto l’elenco se non ne hai ancora collegate. In fondo trovi un’opzione generica: **Altra email** sotto Email, **Link del calendario (ICS)** e **Altro calendario** sotto Calendario. Exchange Server importa le riunioni, quindi si trova sotto Calendario.

Ogni tipo mostra solo le fonti pertinenti. Su una Machine ospitata, sotto **Email** trovi anche **Collega Google**, **Collega Microsoft** e **Collega un’altra email**. In fondo a ogni tipo c’è **Ti manca una fonte? Chiedila.** Quando il modulo di una fonte è aperto, vengono mostrati solo il modulo e **Indietro**.

Se la tua Machine rileva un motivo per aggiungere una fonte, in cima a **Connessioni** compare la sezione **Suggerito per te**, con una breve spiegazione: email da Stripe, riunioni Zoom nel calendario, messaggi con link a Google Docs o una configurazione non completata. La fonte resta anche nel suo gruppo, contrassegnata come **Suggerito**. Questi dati vengono conteggiati sulla tua Machine e non escono da lì. Una fonte già connessa non viene mai suggerita.

Microsoft Teams compare due volte: sotto **Chat** per le chat e sotto **Riunioni** come **Riunioni Teams** per le note delle riunioni. Entrambe usano lo stesso accesso Microsoft, quindi collegandone una si collega anche l’altra.

Se una fonte è già collegata, l’elenco lo indica insieme al relativo account. Selezionala per aggiungerne un’altra accanto: il modulo lo specifica e include un link a quella già collegata.

Inserisci i dati richiesti, come una chiave o un indirizzo, scegli **Lavoro** con il nome dell’azienda oppure **Personale** (per email e calendari ti verrà chiesto solo se l’indirizzo non basta a capirlo), poi premi **Collega**. Per un sito come LinkedIn o X, si apre la pagina di accesso nel browser della tua Machine e la procedura continua da sola una volta effettuato l’accesso. GitHub, WhatsApp e Codex mostrano un codice da inserire; per le chat di Telegram e Signal, invece, un codice QR da scansionare.

Se l’accesso a LinkedIn si blocca, scegli **Usa il browser della tua Machine** per riprendere da dove eri rimasto.

**Annulla** interrompe la procedura. Se esci prima di finirla, riapri **Connessioni** da qualsiasi dispositivo e riprenderai dallo stesso passaggio. Una volta collegata, la tua Machine inizia subito a leggere la fonte e mostra come procede la prima sincronizzazione.

Su una Machine ospitata, le fonti con una propria procedura di accesso si collegano qui: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Scegli **Lavoro** o **Personale** e premi il pulsante di accesso, per esempio **Accedi con Google**. Tornerai al modulo, che mostrerà l’esito. Anche per GitHub, WhatsApp, Codex, le chat di Telegram e il tuo telefono Android il codice viene mostrato qui.

Se LinkedIn o X è ancora in attesa del tuo accesso, l’altra connessione continua a mostrare il proprio codice o esito. Premi **Indietro** in quel modulo per riprendere l’accesso in sospeso. Se provi ad aggiungere un’altra fonte che esegue la configurazione sulla tua Machine, ti verrà chiesto di completare o interrompere quella in sospeso.

Sul tuo computer, le stesse fonti consentono l’accesso dopo aver abbinato la tua Machine al tuo account: la prima volta premi **Abbina questa Machine**. Alcune offrono anche un altro metodo, come un’app o una chiave personale.

**Riconnetti** nella scheda di una fonte apre lo stesso modulo. Lo stesso vale per **Riconnetti** e **Completalo** in **Serve il tuo intervento**. Sul tuo computer, `assistant connect` fa la stessa cosa da un terminale.

## Lavoro o personale

Ogni fonte è classificata come lavoro, per un’azienda che indichi, oppure personale. Puoi cambiarla in **Dettagli**: il menu mostra le tue aziende, **Personale** e **Lavoro, un’altra azienda…**. **Stimato** indica che la tua Machine ha dedotto la categoria dall’indirizzo. Le attività di lavoro aspettano i tuoi giorni lavorativi.

Per le email e i calendari di Google e Microsoft, la categoria viene dedotta dall’indirizzo quando è chiara: un provider di posta come Gmail o Outlook.com indica un account personale, mentre il dominio del tuo team indica un account di lavoro. Se l’indirizzo contiene il nome di un’azienda che hai già collegato per lavoro, per esempio acme.io accanto ad acme.com, la fonte viene associata a quell’azienda.

Negli altri casi, ti verrà chiesto di scegliere subito dopo l’accesso. **Cambia** ti permette di impostare la categoria. Se in seguito le tue email indicano il contrario, l’attività **Sfrutta al meglio The Machine** ti chiederà una volta se vuoi cambiarla.

## Autorizzazioni

Una fonte può importare dati (che diventano attività), eseguire azioni per le tue attività (leggere un documento oppure inviare, rispondere o modificare qualcosa dopo la tua approvazione) o fare entrambe le cose. In **Dettagli** trovi un interruttore per ciascuna autorizzazione, con il nome usato dalla fonte:

- Email: **Leggere le email** e **Inviare email previa approvazione**.
- Google Calendar: **Leggere gli eventi** e **Aggiungere e modificare eventi previa approvazione**.
- Chat: **Inviare messaggi previa approvazione**. Intercom: **Inviare risposte previa approvazione**.
- Documenti e Notion: **Leggere commenti e condivisioni** (Notion: **Leggi pagine e commenti**) e **Aprire documenti e apportare modifiche previa approvazione** (Notion: **Aprire pagine e apportare modifiche previa approvazione**).
- Linear: **Leggere le segnalazioni** e **Aggiungere e aggiornare segnalazioni previa approvazione**.
- Todoist, TickTick, Microsoft To Do e Google Tasks: **Aggiungere e chiudere compiti**.
- Obsidian: **Modificare note previa approvazione**.

Uno degli interruttori resta sempre attivo. Per disattivare entrambe le autorizzazioni, disconnetti la fonte. Le chat, le app per le attività e Obsidian hanno solo il secondo interruttore: tutto ciò che importano viene sempre acquisito.

Se disattivi il primo interruttore, la fonte non viene sincronizzata. Se disattivi il secondo, la tua Machine non leggerà, preparerà bozze o modificherà mai contenuti usando quella fonte. Per Obsidian, **Modificare note previa approvazione** è disattivato finché non lo attivi.

## Rimuovi una fonte

Apri la fonte, vai su **Dettagli** e premi **Disconnetti**. La fonte smette di essere letta. I dati già importati restano.

Su una Machine ospitata, la disconnessione di Google Meet, Google Tasks, Slack, Zoom, Stripe e Salesforce richiede un minuto o due. Per un account Google o Microsoft condiviso da più connessioni, viene mostrato **Disconnetti ↗**, che apre la pagina di configurazione. Per Google Docs, Microsoft OneDrive, Teams e To Do viene mostrato **Rimuovi ↗**, che apre la riga corrispondente nella stessa pagina.

**Disconnesso di recente** mostra gli account Google, Microsoft, Zoom, Slack, Stripe e Salesforce rimossi negli ultimi 30 giorni, con la data della rimozione. Finché il servizio non la conferma, viene mostrato lo stato In sospeso e la procedura continua a riprovare. Un account Google viene mostrato una sola volta, anche se Google Meet o Docs avevano un accesso separato. Ogni account appare sotto il proprio tipo: un account Google o Microsoft sotto **Email**, Slack sotto **Chat**.

## Accessi salvati

Per accedere a siti come LinkedIn o X, seleziona **Salva per la prossima volta**. A quel punto il sito compare in **Accessi** e, quando ti disconnette dalla tua Machine, puoi accedere di nuovo con un solo tocco. Le password restano crittografate sulla tua Machine. **Dimentica** rimuove un accesso salvato.

Un sito può avere più account, per esempio **Lavoro** e **Personale**. **Salva come** propone la categoria dell’attività; **Altro nome…** ti permette di specificarne una. Le attività usano l’account più adatto. Se non è chiaro quale usare, una finestra di dialogo te lo chiede una volta e memorizza la scelta per quell’attività.

In **Accessi** ogni sito compare una volta, con i relativi account sotto: il nome utente e un menu con la categoria. Puoi cambiarla in qualsiasi momento da lì. Gli accessi salvati prima dell’aggiunta delle categorie mostrano **Lavoro o personale?** finché non ne scegli una. Se cambi la categoria, l’attività che usava quell’accesso ti chiederà di sceglierlo di nuovo.

**Importa** trasferisce gli accessi salvati da un gestore di password. Scegline uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: la pagina di esportazione si apre nel browser della tua Machine, visibile direttamente nella finestra di dialogo, come per l’opzione **Fallo** di un’attività. Accedi e la tua Machine proseguirà con l’esportazione. Una riga indica cosa devi fare, per esempio inserire la password principale. LastPass invia un link per confermare l’esportazione: la tua Machine la avvia una volta e apre il link automaticamente quando l’email arriva in una casella collegata entro 10 minuti. Altrimenti ti chiederà di confermare e ripetere l’esportazione. Sul telefono, la visualizzazione si ingrandisce nel punto in cui devi digitare. Se la pagina non corrisponde a quella prevista, vengono mostrati i passaggi da completare manualmente. La tua Machine recupera il file, lo legge una volta e lo elimina.
- **1Password**: esporta un file CSV dall’app 1Password su un computer, poi seleziona quel file. Se `op` di 1Password è connesso sulla tua Machine, i dati vengono importati da lì (lo stesso vale per `lpass` di LastPass).
- **Da un file esportato**: un file CSV da 1Password, LastPass, Bitwarden o Chrome. Eliminalo quando hai finito.

Poi seleziona gli accessi da conservare. La tua Machine non accede mai al tuo gestore di password, non inserisce né legge la sua password principale e non mostra la pagina all’assistente: la password la inserisci tu direttamente nella pagina.

Un accesso salvato viene usato solo per il suo indirizzo web: lo stesso sito, `https` e la stessa porta. Non viene usato per indirizzi simili o per altri sottodomini.

## Controlli

**Controlli** mostra come la tua Machine legge i dati in arrivo: i controlli recenti e cosa ha trovato ciascuno. Vedi [Niente attività nuove](reviews-paused.md).

Ogni connessione ha un articolo dedicato in questa sezione, con i dati che legge e ciò che può inviare.
