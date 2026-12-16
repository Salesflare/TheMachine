---
title: Connessioni
area: connections
summary: Tutte le tue fonti in un unico posto: controlla come stanno, aggiungine una o disconnettila.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 27c0bd1c6072fdcc
---
## Come stanno

La scheda **Connessioni** mostra le tue fonti divise per tipo, con **Accessi** e **Controlli** in fondo. Sul telefono, tocca un tipo per aprirlo e **Connessioni** per tornare indietro. Si apre per prima la categoria con una fonte che richiede il tuo intervento. Ogni fonte è mostrata in una riga: puoi vedere come sta (Connessa, In attesa della prima sincronizzazione, Riconnessione automatica o Serve il tuo intervento) e cosa ha ricevuto di recente. Tocca una fonte per aprire la scheda e **Dettagli**.

Una sincronizzazione non riuscita, recuperata da quella successiva, è mostrata in grigio. Solo un errore ancora presente nell’ultima sincronizzazione viene segnalato come problema, con l’indicazione di quando verrà riprovata.

Un connettore creato dalla tua Machine aspetta almeno un minuto tra le normali letture. Può leggere più spesso quando ha più dati da recuperare, poi torna al ritmo abituale se diverse letture non trovano niente di nuovo.

I conteggi mostrano tutto quello che ha recuperato, inclusa la [cronologia](history.md), quello che è arrivato nelle ultime 24 ore e quello che non è ancora stato controllato. Per un calendario, viene conteggiato il numero di eventi.

Ogni fonte prende il nome dal suo account, come lo chiama il servizio: il tuo indirizzo, un profilo X, un’area di lavoro Slack o la persona a cui appartiene Signal o Telegram. Sotto il nome trovi prima **Lavoro** o **Personale**, poi l’indirizzo o il nome utente, se non è già indicato. Se ci sono due fonti dello stesso tipo con lo stesso nome, viene mostrato anche un elemento per distinguerle, come Slack o X oppure l’indirizzo dell’area di lavoro.

Ogni fonte indica anche in una riga cosa recupera e, se può eseguire azioni, che lo farà solo dopo che premi **Invia** o dai l’approvazione.

## Aggiungere una fonte

Apri un tipo (**Email**, **Calendario**, **Chat**, **Riunioni**, **Documenti e file**, **Clienti**, **Progetti e attività**, **Codice**, **Altro**) e scegli una fonte sotto **Aggiungine un altro**, oppure sotto l’elenco se non ne hai ancora collegata nessuna. In fondo trovi un’opzione generica: **Altra email** in Email, **Link del calendario (ICS)** e **Altro calendario** in Calendario. Exchange Server recupera le riunioni, quindi lo trovi in Calendario.

Ogni tipo mostra solo le proprie fonti. Su una Machine ospitata, in **Email** trovi anche **Collega Google**, **Collega Microsoft** e **Collega un’altra email**. In fondo a ogni tipo trovi **Ti manca una fonte? Richiedila.** Quando è aperto il modulo di una fonte, sono visibili solo il modulo e **Indietro**.

Quando la tua Machine rileva un motivo per aggiungere una fonte, in cima a **Connessioni** compare la sezione **Suggerito per te**, con il motivo indicato in una riga: email da Stripe, riunioni Zoom nel calendario, messaggi con link a Google Docs oppure una configurazione non completata. La fonte rimane anche nel suo gruppo, contrassegnata come **Suggerito**. Questi dati vengono conteggiati sulla tua Machine e non vengono trasmessi. Una fonte collegata non viene mai suggerita.

Microsoft Teams compare due volte: in **Chat** per le chat e in **Riunioni** come **Riunioni Teams** per le note delle riunioni. Entrambe usano lo stesso accesso Microsoft, quindi collegandone una colleghi anche l’altra.

Nell’elenco, le fonti che hai già collegato sono indicate con il relativo account. Selezionale per aggiungerne un’altra accanto: il modulo lo specifica e include un link a quella che hai già.

Inserisci i dati richiesti, come una chiave o un indirizzo, scegli **Lavoro** con il nome dell’azienda oppure **Personale** (per email e calendari viene chiesto solo se l’indirizzo non lo indica già), poi premi **Collega**. Se la fonte è un sito come LinkedIn o X, si apre la schermata di accesso nel browser della tua Machine e la procedura continua automaticamente dopo l’accesso. GitHub, WhatsApp e Codex mostrano un codice da inserire; per le chat Telegram e Signal viene mostrato un codice QR da scansionare.

Se l’accesso a LinkedIn si blocca, scegli **Usa il browser della tua Machine** per riprendere da dove eri rimasto.

**Annulla** interrompe l’aggiunta. Hai chiuso prima di terminare? Riapri **Connessioni** da qualsiasi dispositivo: riprenderai dal punto in cui eri arrivato. Una volta collegata, la tua Machine inizia subito a leggerla e mostra l’andamento della prima sincronizzazione.

Su una Machine ospitata, le fonti che richiedono un proprio accesso consentono di accedere direttamente da qui: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Scegli **Lavoro** o **Personale** e premi il pulsante di accesso, per esempio **Accedi con Google**. Tornerai a questo modulo, dove vedrai l’esito. Anche qui vengono mostrati i codici per GitHub, WhatsApp, Codex, le chat Telegram e il tuo telefono Android.

Se LinkedIn o X è ancora in attesa del tuo accesso, l’altra connessione continua a mostrare il proprio codice o risultato. Premi **Indietro** nel relativo modulo per riprendere l’accesso in attesa. Se provi ad aggiungere un’altra fonte che esegue la configurazione sulla tua Machine, ti verrà chiesto di terminare o interrompere quella in attesa.

Sul tuo computer, le stesse fonti consentono di accedere dopo aver abbinato la tua Machine al tuo account: la prima volta premi **Abbina questa Machine**. Alcune offrono anche un altro metodo, come la tua app o una chiave.

**Riconnetti** su una fonte e in **Serve il tuo intervento** apre lo stesso modulo. Sul tuo computer puoi fare lo stesso da un terminale con `assistant connect`.

## Lavoro o personale

Ogni fonte è classificata come lavorativa, per un’azienda che indichi, oppure personale. Puoi modificarla in **Dettagli**: il menu mostra le tue aziende, **Personale** e **Lavoro, un’altra azienda…**. **Dedotto** significa che la tua Machine ha scelto la categoria in base all’indirizzo. Le attività di lavoro aspettano i tuoi giorni lavorativi.

Per le email e i calendari Google e Microsoft, la categoria viene dedotta dall’indirizzo quando è chiaro: un provider email come Gmail o Outlook.com è Personale, il dominio della tua azienda è Lavoro. Altrimenti ti viene chiesto subito dopo l’accesso. Con **Cambia** puoi impostarla tu. Se in seguito le email indicano l’altra categoria, l’attività **Sfrutta al meglio The Machine** ti chiederà una volta se vuoi modificarla.

## Autorizzazioni

Una fonte può recuperare dati (che diventano attività), svolgere azioni per le tue attività (leggere un documento, inviare o modificare qualcosa dopo la tua approvazione) oppure fare entrambe le cose. In **Dettagli** trovi un interruttore per ciascuna autorizzazione, con il nome usato dalla fonte:

- Email: **Leggere le email** e **Inviare email previa approvazione**.
- Google Calendar: **Leggere gli eventi** e **Aggiungere e modificare eventi previa approvazione**.
- Chat: **Inviare messaggi previa approvazione**. Intercom: **Inviare risposte previa approvazione**.
- Documenti e Notion: **Leggere commenti e condivisioni** (Notion: **Leggi pagine e commenti**) e **Aprire documenti e apportare modifiche previa approvazione** (Notion: **Aprire pagine e apportare modifiche previa approvazione**).
- Linear: **Leggere le segnalazioni** e **Aggiungere e aggiornare segnalazioni previa approvazione**.
- Todoist, Microsoft To Do e Google Tasks: **Aggiungere e chiudere compiti**.
- Obsidian: **Modificare note previa approvazione**.

Un interruttore deve restare attivo: per interrompere entrambe le attività, disconnetti la fonte. Chat, app per le attività e Obsidian hanno solo il secondo interruttore: i dati che recuperano vengono sempre importati.

Se disattivi il primo interruttore, la fonte non si sincronizza. Se disattivi il secondo, la tua Machine non leggerà, preparerà bozze o modificherà più nulla con quella fonte. Per Obsidian, **Modificare note previa approvazione** è disattivato finché non lo attivi.

## Rimuovere una fonte

Apri la fonte, poi **Dettagli** e **Disconnetti**. La fonte smetterà di leggere i dati. Quelli già recuperati rimangono. Su una Machine ospitata, le fonti il cui accesso viene gestito dalla pagina di configurazione (Google, Microsoft, Google Meet, Slack, Zoom, Stripe e Salesforce) mostrano **Disconnetti ↗**, che apre la pagina di configurazione.

**Disconnesso di recente** elenca gli account Google, Microsoft, Zoom, Slack, Stripe e Salesforce rimossi negli ultimi 30 giorni e indica quando è avvenuta la rimozione. Finché il servizio non la conferma, viene mostrato lo stato In attesa e la richiesta continua a essere inviata. Un account Google compare una sola volta, anche se Google Meet o Docs avevano un accesso separato. Ogni account compare nel proprio tipo: un account Google o Microsoft in **Email**, Slack in **Chat**.

## Accessi salvati

Per siti come LinkedIn o X, seleziona **Salva per la prossima volta** quando accedi. Gli accessi vengono quindi elencati in **Accessi** e, se il sito disconnette la tua Machine, puoi accedere di nuovo con un solo tocco. Le password restano crittografate sulla tua Machine. **Dimentica** rimuove un accesso.

Un sito può avere diversi account, per esempio **Lavoro** e **Personale**. **Salva come** propone inizialmente la categoria dell’attività, mentre **Altro nome…** ti permette di scegliere un nome. L’attività accede con l’account adatto. Se non è chiaro quale usare, una finestra di dialogo te lo chiede una volta e ricorda la scelta per quell’attività.

In **Accessi**, ogni sito compare una volta con gli account sottostanti: il nome utente e un menu con la categoria. Puoi modificarla in qualsiasi momento. Gli accessi salvati prima che esistessero gli account mostrano **Lavoro o personale?** finché non ne scegli uno. Se cambi la categoria, un’attività che usava quell’accesso chiede di nuovo quale usare.

Con **Importa** puoi importare gli accessi da un gestore di password. Scegline uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: la pagina di esportazione si apre nel browser della tua Machine, direttamente nella finestra di dialogo, come succede con l’azione Fallo di un’attività. Accedi e la tua Machine continua fino all’esportazione. Una riga indica cosa resta da fare, per esempio inserire la password principale. LastPass invia un link per confermare l’esportazione: la tua Machine avvia la procedura una volta, poi apre il link quando l’email arriva in una casella collegata entro 10 minuti. Altrimenti ti chiede di confermare ed esportare di nuovo. Sul telefono, la visualizzazione si ingrandisce sul punto in cui devi scrivere. Se la pagina è diversa da quella prevista, vengono invece mostrate le istruzioni per completare la procedura manualmente. La tua Machine recupera il file, lo legge una volta e lo elimina.
- **1Password**: esporta un CSV dall’app 1Password su un computer, poi seleziona quel file. Se `op` di 1Password è collegato alla tua Machine, la tua Machine importa gli accessi da lì (anche `lpass` di LastPass).
- **Da un file esportato**: un CSV di 1Password, LastPass, Bitwarden o Chrome. Eliminalo quando hai finito.

Poi seleziona gli accessi da conservare. La tua Machine non accede mai al gestore di password al posto tuo, non inserisce né legge la password principale e non mostra la pagina all’assistente: la password la inserisci tu direttamente nella pagina.

Un accesso salvato viene usato solo per il suo indirizzo web: lo stesso sito, `https` e la stessa porta. Non per un indirizzo simile o un altro sottodominio.

## Controlli

**Controlli** mostra come la tua Machine legge i dati in arrivo: i controlli recenti e cosa ha trovato ciascuno. Vedi [Niente attività nuove](reviews-paused.md).

Ogni connessione ha un articolo dedicato in questa sezione, con i dati che legge e quelli che può inviare.
