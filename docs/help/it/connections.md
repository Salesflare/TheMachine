---
title: Connessioni
area: connections
summary: Controlla lo stato delle tue fonti, aggiungine una o disconnettine una.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: b647e26b49b1ff89
---
## Come stanno andando

La scheda **Connessioni** elenca le tue fonti per tipo, con **Accessi** e **Controlli** sotto una linea. Sul telefono, tocca un tipo per aprirlo e **Connessioni** per tornare indietro. Si apre per primo il tipo con una fonte che richiede il tuo intervento. Ogni fonte è una riga con il suo stato (Connessa, In attesa della prima sincronizzazione, Riconnessione automatica o Serve il tuo aiuto) e ciò che ha ricevuto di recente. Toccala per aprire la scheda e **Dettagli**.

Una sincronizzazione non riuscita, recuperata da quella successiva, appare in grigio. Solo un errore che è ancora il più recente viene segnalato come problema, con l’orario del prossimo tentativo.

Un connettore creato dalla tua Machine aspetta almeno un minuto tra le normali letture. Può leggere più spesso quando ha più elementi da importare, poi torna al ritmo abituale se diverse letture non trovano nulla di nuovo. Se il suo codice smette di funzionare, per esempio dopo un aggiornamento, si ferma solo quel connettore. La sua scheda mostra **Il codice va aggiornato**: chiedi a The Machine di correggerlo in chat e la lettura riprenderà automaticamente.

I conteggi mostrano tutto ciò che ha importato, compresa la [cronologia](history.md), ciò che è arrivato nelle ultime 24 ore e ciò che non è ancora stato controllato. Per un calendario, il conteggio indica gli eventi.

Ogni fonte prende il nome dal suo account, così come lo chiama il servizio: il tuo indirizzo, un profilo X, uno spazio di lavoro Slack o la persona a cui appartiene Signal o Telegram. Sotto il nome trovi prima **Lavoro** o **Personale**, poi l’indirizzo o il nome utente se non è già indicato. Se due fonti dello stesso tipo hanno lo stesso nome, viene mostrato anche un dettaglio che le distingue, come Slack o X, oppure l’indirizzo dello spazio di lavoro.

Ogni fonte indica anche in una riga cosa importa e, se può eseguire azioni, specifica che lo fa solo dopo che premi **Invia** o dai l’ok.

## Aggiungere una fonte

Apri un tipo (**Email**, **Calendario**, **Chat**, **Riunioni**, **Documenti e file**, **Clienti**, **Progetti e attività**, **Codice**, **Altro**) e scegli una fonte sotto **Aggiungine un altro**, oppure sotto l’elenco se non ne hai ancora collegate. In fondo trovi un’opzione generica: **Altra email** sotto Email, **Link del calendario (ICS)** e **Altro calendario** sotto Calendario. Exchange Server importa le riunioni, quindi si trova sotto Calendario.

Ogni tipo offre solo le fonti corrispondenti. Su una Machine ospitata, **Email** include anche **Collega Google**, **Collega Microsoft** e **Collega un’altra email**. Alla fine di ogni tipo trovi **Ti manca una fonte? Chiedila.** Quando il modulo di una fonte è aperto, vengono mostrati solo il modulo e **Indietro**.

**Suggerito per te** appare in cima a **Connessioni** quando la tua Machine rileva un motivo per consigliarti una fonte, spiegato in una riga: email da Stripe, riunioni Zoom nel calendario, messaggi con link a Google Docs o una configurazione non completata. La fonte resta anche nel suo gruppo, contrassegnata come **Suggerito**. Questi elementi vengono conteggiati sulla tua Machine, senza che nulla ne esca. Una fonte già collegata non viene mai suggerita.

Microsoft Teams appare due volte: sotto **Chat** per le chat e sotto **Riunioni** come **Riunioni Teams** per le note delle riunioni. Entrambe usano lo stesso accesso Microsoft, quindi collegarne una collega anche l’altra.

Nell’elenco, le fonti che hai già collegato sono indicate insieme al relativo account. Selezionane una per aggiungerne un’altra: il modulo lo specifica e include un link a quella che hai già.

Inserisci i dati richiesti, come una chiave o un indirizzo, scegli **Lavoro** e l’azienda oppure **Personale** (per email e calendari la scelta viene richiesta solo se l’indirizzo non è sufficiente), poi premi **Collega**. Se si tratta di un sito come LinkedIn o X, il suo accesso si apre nel browser della tua Machine e la procedura continua automaticamente dopo l’accesso. GitHub, WhatsApp e Codex mostrano un codice da inserire; le chat di Telegram e Signal mostrano un codice QR da scansionare.

Se l’accesso a LinkedIn si blocca, scegli **Usa il browser della tua Machine** per riprendere da dove eri rimasto.

Premi **Annulla** per interrompere l’aggiunta. Hai chiuso prima di finire? Riapri **Connessioni** da qualsiasi dispositivo e riprenderai dallo stesso passaggio. Una volta collegata, la tua Machine inizia subito a leggerla e mostra l’andamento della prima sincronizzazione.

Su una Machine ospitata, gli accessi delle fonti che ne richiedono uno si completano qui: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Scegli **Lavoro** o **Personale** e premi il pulsante di accesso, per esempio **Accedi con Google**. Tornerai al modulo, che mostrerà l’esito. Anche GitHub, WhatsApp, Codex, le chat di Telegram e il tuo telefono Android mostrano qui il relativo codice.

Se LinkedIn o X è ancora in attesa del tuo accesso, l’altra connessione continua a mostrare il proprio codice o risultato. Premi **Indietro** da quel modulo per riprendere l’accesso in attesa. Se provi ad aggiungere un’altra fonte che esegue la configurazione sulla tua Machine, ti verrà chiesto di terminare o interrompere quella in attesa.

Sul tuo computer, queste stesse fonti permettono di accedere dopo aver abbinato la tua Machine al tuo account: la prima volta premi **Abbina questa Machine**. Alcune offrono anche un altro metodo, per esempio la tua app o una chiave.

**Riconnetti**, sulla fonte o in **Serve il tuo intervento**, apre lo stesso modulo. Sul tuo computer, `assistant connect` fa lo stesso da un terminale.

## Lavoro o personale

Ogni fonte viene considerata di lavoro (per un’azienda che indichi) oppure personale. Puoi cambiarla in **Dettagli**: il menu elenca le tue aziende, **Personale** e **Lavoro, un’altra azienda…**. **Indovinato** significa che la tua Machine ha fatto una stima in base all’indirizzo. Le attività di lavoro attendono i tuoi giorni lavorativi.

Per email e calendari Google e Microsoft, la categoria viene scelta in base all’indirizzo quando è chiaro: un provider di posta come Gmail o Outlook.com è Personale, il dominio del tuo team è Lavoro. Se l’indirizzo contiene il nome di un’azienda che hai già collegato per lavoro, per esempio acme.io accanto ad acme.com, viene associato a quell’azienda.

Altrimenti ti viene chiesto una volta, subito dopo l’accesso. **Cambia** ti permette di scegliere. Se in seguito le email indicano l’altra categoria, l’attività **Sfrutta al meglio The Machine** ti chiederà una volta se vuoi cambiarla.

## Autorizzazioni

Una fonte può importare contenuti, che diventano attività, eseguire azioni per le tue attività (leggere un documento, oppure inviare, rispondere o modificare qualcosa dopo la tua approvazione) o fare entrambe le cose. In **Dettagli** trovi un interruttore per ciascuna autorizzazione, descritto con le parole usate dalla fonte:

- Email: **Leggere le email** e **Inviare email previa approvazione**.
- Google Calendar: **Leggere gli eventi** e **Aggiungere e modificare eventi previa approvazione**.
- Chat: **Inviare messaggi previa approvazione**. Intercom: **Inviare risposte previa approvazione**.
- Documenti e Notion: **Leggere commenti e condivisioni** (Notion: **Leggi pagine e commenti**) e **Aprire documenti e apportare modifiche previa approvazione** (Notion: **Aprire pagine e apportare modifiche previa approvazione**).
- Linear: **Leggere le segnalazioni** e **Aggiungere e aggiornare segnalazioni previa approvazione**.
- Todoist, TickTick, Microsoft To Do e Google Tasks: **Aggiungere e chiudere compiti**.
- Obsidian: **Modificare note previa approvazione**.

Uno degli interruttori resta sempre attivo. Per disattivarli entrambi, disconnetti la fonte. Una chat, un’app per le attività e Obsidian hanno solo il secondo interruttore: tutto ciò che importano viene sempre ricevuto.

Se disattivi il primo interruttore, la fonte non si sincronizza. Se disattivi il secondo, la tua Machine non legge, prepara bozze o modifica mai nulla con quella fonte. Per Obsidian, **Modificare note previa approvazione** è disattivato finché non lo attivi.

## Rimuovere una fonte

Apri la fonte, poi **Dettagli** e **Disconnetti**. La fonte smette di essere letta. Ciò che è già stato importato resta. Su una Machine ospitata, per Google Meet, Google Tasks, Slack, Zoom, Stripe e Salesforce la disconnessione richiede uno o due minuti. Un account Google o Microsoft può essere condiviso da più connessioni; in tal caso appare **Disconnetti ↗**, che apre la pagina di configurazione.

**Disconnesso di recente** elenca gli account Google, Microsoft, Zoom, Slack, Stripe e Salesforce che hai rimosso negli ultimi 30 giorni, con la data. Finché il servizio non conferma, viene mostrato lo stato In sospeso e la Machine continua a riprovare. Un account Google appare una sola volta, anche se Google Meet o Docs aveva un proprio accesso. Ogni account appare nel tipo corrispondente: gli account Google o Microsoft sotto **Email**, Slack sotto **Chat**.

## Accessi salvati

Per siti come LinkedIn o X, seleziona **Salva per la prossima volta** quando accedi. Da quel momento, **Accessi** li elenca e, se il sito disconnette la tua Machine, basta un tocco per accedere di nuovo. Le password restano crittografate sulla tua Machine. **Dimentica** rimuove un accesso.

Un sito può avere più account, per esempio **Lavoro** e **Personale**. **Salva come** parte dalla categoria dell’attività, mentre **Altro nome…** permette di usare un nome a tua scelta. Un’attività accede con l’account più adatto. Se non è chiaro quale usare, una finestra di dialogo te lo chiede una volta e ricorda la scelta per quell’attività.

**Accessi** elenca ogni sito una sola volta, con i relativi account sotto: il nome utente e un menu con la categoria. Puoi cambiarla in qualsiasi momento. Gli accessi salvati prima che fossero disponibili più account mostrano **Lavoro o personale?** finché non ne scegli una. Se cambi categoria, l’attività che usava quell’accesso ti chiederà di selezionarlo di nuovo.

**Importa** aggiunge gli accessi da un gestore di password. Scegline uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: la pagina di esportazione si apre nel browser della tua Machine, direttamente nella finestra di dialogo, come quando premi **Fallo** su un’attività. Accedi e la tua Machine prosegue con l’esportazione. Una riga indica cosa resta da fare, per esempio inserire la password principale. LastPass invia un link per confermare l’esportazione: la tua Machine avvia la procedura una volta e apre il link automaticamente quando l’email arriva in una casella collegata entro 10 minuti. Altrimenti ti chiede di confermare ed esportare di nuovo. Sul telefono, la schermata si ingrandisce nel punto in cui devi digitare. Se la pagina è diversa dal previsto, vengono mostrati i passaggi da completare manualmente. La tua Machine acquisisce il file, lo legge una volta e lo elimina.
- **1Password**: esporta un file CSV dall’app 1Password su un computer, poi seleziona il file. Se `op` di 1Password è collegato alla tua Machine, la Machine importa i dati da lì (vale anche per `lpass` di LastPass).
- **Da un file esportato**: un CSV di 1Password, LastPass, Bitwarden o Chrome. Eliminalo una volta finito.

Poi seleziona gli accessi da conservare. La tua Machine non accede mai al tuo gestore di password al posto tuo, non inserisce né legge la password principale e non mostra la pagina all’assistente. La password la inserisci tu direttamente nella pagina.

Un accesso salvato viene usato solo per il suo indirizzo web: stesso sito, `https` e porta. Non viene usato per un indirizzo simile o per un altro sottodominio.

## Controlli

**Controlli** mostra come la tua Machine legge ciò che riceve: i controlli recenti e i risultati di ciascuno. Consulta [Niente attività nuove](reviews-paused.md).

Ogni connessione ha un articolo dedicato in questa sezione, con i contenuti che legge e ciò che può inviare.
