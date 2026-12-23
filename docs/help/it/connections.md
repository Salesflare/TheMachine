---
title: Connessioni
area: connections
summary: Tutte le tue fonti in un unico posto: controlla come vanno, aggiungine una o disconnettila.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 7c198b338b3d385a
---
## Come vanno

La scheda **Connessioni** elenca le tue fonti per categoria, con **Accessi** e **Controlli** sotto una linea. Sul telefono, tocca una categoria per aprirla e **Connessioni** per tornare indietro. Si apre per prima la categoria con una fonte che richiede il tuo intervento. Ogni fonte è una riga: mostra come va (Connessa, In attesa della prima sincronizzazione, Riconnessione automatica o Serve il tuo aiuto) e cosa è arrivato di recente. Toccala per aprire la scheda e **Dettagli**.

Una sincronizzazione non riuscita, recuperata da quella successiva, viene mostrata in grigio. Solo un errore che è ancora il più recente viene segnalato come problema, indicando quando verrà fatto un nuovo tentativo.

Un connettore creato dalla tua Machine aspetta almeno un minuto tra le normali letture. Può leggere più rapidamente quando ha più contenuti da importare, poi torna al ritmo abituale se più letture di seguito non trovano niente di nuovo. Se il suo codice smette di funzionare, per esempio dopo un aggiornamento, si ferma solo quel connettore. La sua scheda mostra **Il codice va aggiornato**: chiedi alla tua assistente di correggerlo in chat e la lettura riprenderà da sola.

I conteggi mostrano tutto quello che ha importato, compresa la [cronologia](history.md), quello che è arrivato nelle ultime 24 ore e quello che non è ancora stato controllato. Per un calendario, viene contato il numero di eventi.

Ogni fonte prende il nome dal suo account, come lo chiama il servizio: il tuo indirizzo, un profilo X, un’area di lavoro Slack o la persona a cui appartiene l’account Signal o Telegram. Sotto il nome trovi prima **Lavoro** o **Personale**, poi l’indirizzo o il nome utente se non è già indicato. Se due fonti dello stesso tipo hanno lo stesso nome, viene mostrato anche un dettaglio che le distingue, come Slack o X, oppure l’indirizzo dell’area di lavoro.

Ogni fonte descrive anche in una riga cosa importa e, se può eseguire azioni, specifica che lo fa solo dopo che premi **Invia** o dai l’approvazione.

## Aggiungere una fonte

Apri una categoria (**Email**, **Calendario**, **Chat**, **Riunioni**, **Documenti e file**, **Clienti**, **Progetti e attività**, **Codice**, **Altro**) e scegli una fonte sotto **Aggiungine un altro**, oppure sotto l’elenco se non ne hai ancora collegate. In fondo trovi le opzioni generiche: **Altra email** sotto Email, **Link del calendario (ICS)** e **Altro calendario** sotto Calendario. Exchange Server legge le riunioni, quindi si trova sotto Calendario.

Ogni categoria mostra solo le fonti pertinenti. Su una Machine ospitata, in **Email** trovi anche **Collega Google**, **Collega Microsoft** e **Collega un’altra email**. In fondo a ogni categoria trovi **Manca una fonte? Chiedila.** Quando è aperto il modulo di una fonte, vengono mostrati solo il modulo e **Indietro**.

**Suggerito per te** appare in cima a **Connessioni** quando la tua Machine rileva un motivo per suggerire una fonte. Il motivo è descritto in una riga: email da Stripe, riunioni Zoom nel tuo calendario, messaggi con link a Google Docs oppure una configurazione non completata. La fonte resta anche nel suo gruppo, contrassegnata come **Suggerito**. La tua Machine conta queste informazioni al suo interno: non viene inviato nulla all’esterno. Una fonte già connessa non viene mai suggerita.

Microsoft Teams compare in due punti: sotto **Chat** per le chat e sotto **Riunioni** come **Riunioni Teams** per le note delle riunioni. Entrambe usano lo stesso accesso Microsoft, quindi collegandone una si collega anche l’altra.

Nell’elenco, le fonti che hai già collegato sono indicate con il relativo account. Selezionane una per aggiungerne un’altra dello stesso tipo: il modulo lo specifica e include un link alla fonte già collegata.

Inserisci i dati richiesti, come una chiave o un indirizzo, scegli **Lavoro** con il nome dell’azienda oppure **Personale**. Per email e calendari, la scelta viene richiesta solo se l’indirizzo non è sufficiente per determinarla. Poi premi **Collega**. Per servizi come LinkedIn o X si apre la pagina di accesso nel browser della tua Machine. Una volta effettuato l’accesso, la procedura continua da sola. GitHub, WhatsApp e Codex mostrano un codice da inserire; per le chat di Telegram e Signal mostrano un codice QR da scansionare.

Se non riesci a completare l’accesso a LinkedIn, scegli **Usa il browser della tua Machine** per continuare da dove eri rimasto.

**Annulla** interrompe l’aggiunta. Se hai chiuso la procedura prima di terminarla, riapri **Connessioni** da qualsiasi dispositivo per riprendere dallo stesso punto. Dopo il collegamento, la tua Machine inizia subito a leggere la fonte e mostra l’andamento della prima sincronizzazione.

Su una Machine ospitata, le fonti che richiedono un accesso dedicato si collegano direttamente qui: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Scegli **Lavoro** o **Personale**, poi premi il pulsante di accesso, per esempio **Accedi con Google**. Tornerai a questo modulo, che mostra l’esito della procedura. Anche GitHub, WhatsApp, Codex, le chat di Telegram e il tuo telefono Android mostrano qui il codice.

Se LinkedIn o X è ancora in attesa che tu effettui l’accesso, l’altra connessione continua a mostrare il proprio codice o risultato. Premi **Indietro** in quel modulo per riprendere l’accesso in sospeso. Se provi ad aggiungere un’altra fonte che esegue la configurazione sulla tua Machine, ti verrà chiesto di terminare o interrompere quella in sospeso.

Sul tuo computer, le stesse fonti permettono di accedere dopo che la tua Machine è stata abbinata al tuo account. La prima volta, premi **Abbina questa Machine**. Alcune fonti offrono anche un altro metodo, come un’app o una chiave personale.

**Riconnetti**, nella scheda di una fonte e in **Serve il tuo intervento**, apre lo stesso modulo. Sul tuo computer, `assistant connect` fa la stessa cosa da un terminale.

## Lavoro o personale

Ogni fonte è classificata come lavoro, per un’azienda che indichi, oppure personale. Puoi modificare la scelta in **Dettagli**: il menu mostra ciascuna delle tue aziende, **Personale** e **Lavoro, un’altra azienda…**. **Dedotto** significa che la tua Machine ha fatto una scelta in base all’indirizzo. Le attività di lavoro aspettano i tuoi giorni lavorativi.

Per le email e i calendari Google e Microsoft, la categoria viene scelta in base all’indirizzo quando è chiaro: un provider di posta come Gmail o Outlook.com è Personale, mentre il dominio del tuo team è Lavoro. Un indirizzo con il nome di un’azienda che hai già collegato per lavoro, come acme.io oltre ad acme.com, viene assegnato a quell’azienda.

Negli altri casi, ti viene chiesto subito dopo l’accesso. **Cambia** ti permette di scegliere. Se in seguito le email indicano l’altra categoria, l’attività **Sfrutta al meglio The Machine** ti chiederà una volta se vuoi cambiarla.

## Funzionalità

Una fonte può importare contenuti, che diventano attività, svolgere azioni per le tue attività, come leggere un documento, inviare o rispondere a un messaggio o modificare qualcosa dopo la tua approvazione, oppure fare entrambe le cose. In **Dettagli** trovi un interruttore per ciascuna funzionalità, con il nome usato dalla fonte:

- Email: **Leggere le email** e **Inviare email previa approvazione**.
- Google Calendar: **Leggere gli eventi** e **Aggiungere e modificare eventi previa approvazione**.
- Chat: **Inviare messaggi previa approvazione**. Intercom: **Inviare risposte previa approvazione**.
- Documenti e Notion: **Leggere commenti e condivisioni** (Notion: **Leggi pagine e commenti**) e **Aprire documenti e apportare modifiche previa approvazione** (Notion: **Aprire pagine e apportare modifiche previa approvazione**).
- Linear: **Leggere le segnalazioni** e **Aggiungere e aggiornare segnalazioni previa approvazione**.
- Todoist, TickTick, Microsoft To Do e Google Tasks: **Aggiungere e chiudere compiti**.
- Obsidian: **Modificare note previa approvazione**.

Una funzionalità è sempre attiva: per fermarle entrambe, disconnetti la fonte. Per una chat, un’app per le attività o Obsidian è disponibile solo il secondo interruttore: i contenuti importati vengono sempre acquisiti.

Se disattivi il primo interruttore, la fonte non si sincronizza. Se disattivi il secondo, la tua Machine non legge, prepara bozze o modifica nulla tramite quella fonte. Per Obsidian, **Modificare note previa approvazione** è disattivato finché non lo attivi.

## Rimuovere una fonte

Apri la fonte, vai su **Dettagli**, poi seleziona **Disconnetti**. La fonte smette di essere letta. I contenuti già importati restano. Su una Machine ospitata, per le fonti il cui accesso è gestito dalla pagina di configurazione (Google, Microsoft, Google Meet, Slack, Zoom, Stripe e Salesforce) appare **Disconnetti ↗**, che apre la pagina di configurazione.

**Disconnesso di recente** elenca gli account Google, Microsoft, Zoom, Slack, Stripe e Salesforce che hai rimosso negli ultimi 30 giorni, con la data. Finché il servizio non conferma la disconnessione, viene mostrato lo stato In sospeso e i tentativi continuano. Un account Google viene mostrato una sola volta, anche se Google Meet o Docs aveva un accesso separato. Ogni account appare nella categoria corrispondente: un account Google o Microsoft sotto **Email**, Slack sotto **Chat**.

## Accessi salvati

Per siti come LinkedIn o X, seleziona **Salva per la prossima volta** quando effettui l’accesso. Li trovi in **Accessi** e, quando un sito disconnette la tua Machine, puoi accedere di nuovo con un tocco. Le password restano crittografate sulla tua Machine. **Dimentica** rimuove un accesso.

Un sito può avere più account, per esempio **Lavoro** e **Personale**. **Salva come** propone inizialmente la categoria dell’attività; **Altro nome…** ti permette di assegnare un nome personalizzato. Un’attività accede con l’account più adatto. Se non è chiaro quale usare, una finestra di dialogo ti chiede quale scegliere e memorizza la scelta per quell’attività.

In **Accessi** ogni sito è elencato una sola volta, con i relativi account sotto: il nome utente e un menu con la categoria. Puoi modificarla in qualsiasi momento. Gli accessi salvati prima che fossero disponibili gli account mostrano **Lavoro o personale?** finché non ne scegli uno. Se cambi la categoria di un accesso usato da un’attività, dovrai scegliere di nuovo.

**Importa** aggiunge gli accessi da un gestore di password. Scegline uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: la pagina di esportazione si apre nel browser della tua Machine, direttamente nella finestra di dialogo, come quando usi **Fallo** per un’attività. Accedi alla pagina e la tua Machine procede con l’esportazione. Una riga indica cosa devi ancora fare, per esempio inserire la password principale. LastPass invia un link per confermare l’esportazione: la tua Machine avvia la procedura una volta e apre il link quando l’email arriva a una casella collegata, entro 10 minuti. Altrimenti ti chiede di confermare e ripetere l’esportazione. Sul telefono, la pagina viene ingrandita nel punto in cui devi digitare. Se la pagina non è come previsto, vengono mostrate le istruzioni per completare la procedura manualmente. La tua Machine acquisisce il file, lo legge una volta e lo elimina.
- **1Password**: esporta un file CSV dall’app 1Password sul computer, poi seleziona il file. Se `op` di 1Password è collegato alla tua Machine, gli accessi vengono letti direttamente da lì. Lo stesso vale per `lpass` di LastPass.
- **Da un file esportato**: un file CSV di 1Password, LastPass, Bitwarden o Chrome. Eliminalo quando hai finito.

Poi seleziona gli accessi da conservare. La tua Machine non accede mai al gestore di password per te, non digita né legge la password principale e non mostra la pagina all’assistente: la password la inserisci tu nella pagina.

Un accesso salvato viene usato solo per il suo indirizzo web: lo stesso sito, `https` e la stessa porta. Non viene usato per un indirizzo simile né per un altro sottodominio.

## Controlli

**Controlli** mostra come la tua Machine legge i contenuti in arrivo: i controlli recenti e ciò che ha trovato. Consulta [Niente attività nuove](reviews-paused.md).

In questa sezione trovi un articolo dedicato a ogni connessione, con informazioni su cosa legge e cosa può inviare.
