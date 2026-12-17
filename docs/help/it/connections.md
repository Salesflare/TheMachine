---
title: Connessioni
area: connections
summary: Le tue fonti in un unico posto: controlla come stanno, aggiungine una o disconnettine una.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: aa0ea9a16d7dbaf9
---
## Come stanno

La scheda **Connessioni** elenca le tue fonti per tipo, con **Accessi** e **Controlli** sotto una linea. Sul telefono, tocca un tipo per aprirlo e **Connessioni** per tornare indietro. Si apre per primo il tipo che contiene una fonte che richiede il tuo intervento. Ogni fonte è una riga: mostra il suo stato (Connessa, In attesa della prima sincronizzazione, Riconnessione automatica o Serve il tuo intervento) e cosa è arrivato di recente. Toccala per aprire la scheda e **Dettagli**.

Una sincronizzazione non riuscita, recuperata da quella successiva, viene mostrata in grigio. Solo un errore ancora presente nell’ultima sincronizzazione viene segnalato come problema, insieme a quando verrà ritentata.

Un connettore creato dalla tua Machine aspetta almeno un minuto tra le normali letture. Può leggere più spesso quando ha più contenuti da importare, poi torna al ritmo abituale se diverse letture non trovano niente di nuovo.

I conteggi mostrano tutto quello che ha importato, compresa la [cronologia](history.md), cosa è arrivato nelle ultime 24 ore e cosa non è ancora stato controllato. Per un calendario, il conteggio indica gli eventi.

Ogni fonte prende il nome dal suo account, nel formato usato dal servizio: il tuo indirizzo, un profilo X, un workspace Slack o la persona a cui appartiene l’account Signal o Telegram. Sotto il nome trovi prima **Lavoro** o **Personale**, poi l’indirizzo o il nome utente, se non sono già indicati nel nome. Se due fonti dello stesso tipo hanno lo stesso nome, viene mostrato anche un elemento che le distingue, come Slack o X oppure l’indirizzo del workspace.

Ogni fonte indica anche in una riga cosa importa e, se può eseguire azioni, che lo fa solo dopo che premi **Invia** o dai l’approvazione.

## Aggiungerne una

Apri un tipo (**Email**, **Calendario**, **Chat**, **Riunioni**, **Documenti e file**, **Clienti**, **Progetti e attività**, **Codice**, **Altro**) e scegli una fonte sotto **Aggiungine un altro**, oppure sotto l’elenco se non ne hai ancora collegata nessuna. In fondo trovi un’opzione generica: **Altra email** sotto Email, **Link del calendario (ICS)** e **Altro calendario** sotto Calendario. Exchange Server importa le riunioni, quindi si trova sotto Calendario.

Ogni tipo mostra solo le proprie fonti. Su una Machine ospitata, **Email** include anche **Collega Google**, **Collega Microsoft** e **Collega un’altra email**; alla fine di ogni tipo trovi **Ti manca una fonte? Chiedila.** Quando è aperto il modulo di una fonte, vengono mostrati solo il modulo e **Indietro**.

**Suggerito per te** compare in cima a **Connessioni** quando la tua Machine rileva un motivo per suggerire una fonte. Il motivo è indicato in una riga: email da Stripe, riunioni Zoom nel tuo calendario, messaggi con link a Google Docs o una configurazione non completata. La fonte resta anche nel suo gruppo, contrassegnata come **Suggerito**. Questi dati vengono conteggiati sulla tua Machine e non escono da lì. Una fonte già collegata non viene mai suggerita.

Microsoft Teams compare due volte: sotto **Chat** per le chat e sotto **Riunioni** come **Riunioni Teams** per le note delle riunioni. Entrambe usano lo stesso accesso Microsoft, quindi collegandone una colleghi anche l’altra.

Se hai già collegato una fonte, l’elenco lo indica insieme al suo account. Selezionala per aggiungerne un’altra accanto: il modulo lo specifica e include un link a quella già collegata.

Inserisci i dati richiesti, ad esempio una chiave o un indirizzo, scegli **Lavoro** con il nome dell’azienda oppure **Personale** (per email e calendari ti viene chiesto solo se l’indirizzo non basta a stabilirlo), quindi premi **Collega**. Per siti come LinkedIn o X, si apre la pagina di accesso nel browser della tua Machine e la procedura continua da sola dopo l’accesso. GitHub, WhatsApp e Codex mostrano un codice da inserire; le chat Telegram e Signal mostrano un codice QR da scansionare.

Se l’accesso a LinkedIn si blocca, scegli **Usa il browser della tua Machine** per riprendere da dove eri rimasto.

**Annulla** interrompe l’aggiunta. Hai chiuso prima di finire? Riapri **Connessioni** da qualsiasi dispositivo e la procedura riprenderà dal passaggio in cui eri rimasto. Una volta collegata, la tua Machine inizia subito a leggerla e mostra lo stato della prima sincronizzazione.

Su una Machine ospitata, le fonti con un proprio accesso si collegano da qui: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Scegli **Lavoro** o **Personale** e premi il pulsante di accesso, ad esempio **Accedi con Google**. Tornerai a questo modulo, che mostrerà com’è andata. Anche GitHub, WhatsApp, Codex, le chat Telegram e il tuo telefono Android mostrano qui il loro codice.

Se LinkedIn o X è ancora in attesa del tuo accesso, l’altra connessione continua a mostrare il proprio codice o risultato. Premi **Indietro** in quel modulo per riprendere l’accesso in attesa. Se provi ad aggiungere un’altra fonte la cui configurazione avviene sulla tua Machine, ti verrà chiesto di completare o interrompere quella in attesa.

Sul tuo computer, le stesse fonti si collegano una volta abbinata la tua Machine al tuo account: la prima volta premi **Abbina questa Machine**. Alcune offrono anche un altro metodo, come una tua app o una chiave.

**Riconnetti**, su una fonte o in **Serve il tuo intervento**, apre lo stesso modulo. Sul tuo computer, `assistant connect` fa lo stesso da terminale.

## Lavoro o personale

Ogni fonte è classificata come lavorativa (per un’azienda che indichi) o personale. Puoi modificarla in **Dettagli**: il menu elenca le tue aziende, **Personale** e **Lavoro, un’altra azienda…**. **Ipotizzato** indica che la tua Machine ha dedotto la categoria dall’indirizzo. Le attività di lavoro aspettano i tuoi giorni lavorativi.

Per le email e i calendari Google e Microsoft, la categoria viene dedotta dall’indirizzo quando è chiaro: un provider di posta come Gmail o Outlook.com indica un account personale; il dominio del tuo team indica un account di lavoro. Se l’indirizzo contiene il nome di un’azienda che hai già collegato per lavoro, come acme.io accanto ad acme.com, viene associato a quell’azienda.

Altrimenti, ti viene chiesto una volta, subito dopo l’accesso. **Cambia** ti permette di scegliere la categoria. Se in seguito le email indicano l’altra categoria, l’attività **Sfrutta al meglio The Machine** ti chiede una volta se vuoi cambiarla.

## Funzionalità

Una fonte può importare contenuti (che diventano attività), eseguire azioni per le tue attività (leggere un documento oppure inviare, rispondere o modificare qualcosa dopo la tua approvazione) oppure fare entrambe le cose. In **Dettagli** trovi un interruttore per ciascuna funzionalità, con il nome specifico della fonte:

- Email: **Leggere le email** e **Inviare email previa approvazione**.
- Google Calendar: **Leggere gli eventi** e **Aggiungere e modificare eventi previa approvazione**.
- Chat: **Inviare messaggi previa approvazione**. Intercom: **Inviare risposte previa approvazione**.
- Documenti e Notion: **Leggere commenti e condivisioni** (Notion: **Leggi pagine e commenti**) e **Aprire documenti e apportare modifiche previa approvazione** (Notion: **Aprire pagine e apportare modifiche previa approvazione**).
- Linear: **Leggere le segnalazioni** e **Aggiungere e aggiornare segnalazioni previa approvazione**.
- Todoist, TickTick, Microsoft To Do e Google Tasks: **Aggiungere e chiudere compiti**.
- Obsidian: **Modificare note previa approvazione**.

Uno degli interruttori resta sempre attivo. Per interrompere entrambe le funzionalità, disconnetti la fonte. Chat, app per le attività e Obsidian hanno solo il secondo interruttore: i contenuti che importano vengono sempre acquisiti.

Se disattivi il primo interruttore, la fonte non viene sincronizzata. Se disattivi il secondo, la tua Machine non la legge, non prepara bozze e non vi apporta modifiche. In Obsidian, **Modificare note previa approvazione** è disattivato finché non lo attivi.

## Rimuoverne una

Apri la fonte, poi **Dettagli** e **Disconnetti**. Smetterà di leggere. I contenuti già importati restano. Su una Machine ospitata, per le fonti il cui accesso è gestito dalla pagina di configurazione (Google, Microsoft, Google Meet, Slack, Zoom, Stripe e Salesforce) compare **Disconnetti ↗**, che apre la pagina di configurazione.

**Disconnesso di recente** elenca gli account Google, Microsoft, Zoom, Slack, Stripe e Salesforce che hai rimosso negli ultimi 30 giorni, con la data. Finché il servizio non conferma la disconnessione, viene indicato lo stato In attesa e la procedura continua a essere tentata. Un account Google compare una sola volta, anche se Google Meet o Docs avevano un proprio accesso. Ogni account compare sotto il proprio tipo: un account Google o Microsoft sotto **Email**, Slack sotto **Chat**.

## Accessi salvati

Per siti come LinkedIn o X, seleziona **Salva per la prossima volta** quando accedi. A quel punto li trovi in **Accessi** e, quando un sito disconnette la tua Machine, puoi accedere di nuovo con un solo tocco. Le password restano crittografate sulla tua Machine. **Dimentica** rimuove un accesso.

Un sito può avere più account, ad esempio **Lavoro** e **Personale**. **Salva come** propone la categoria dell’attività; **Altro nome…** ti permette di sceglierne una. Un’attività accede con l’account più adatto. Se non è chiaro quale usare, una finestra di dialogo te lo chiede una volta e ricorda la scelta per quell’attività.

In **Accessi**, ogni sito compare una sola volta, con i relativi account elencati sotto: il nome utente e un menu con la categoria. Puoi cambiarla dal menu in qualsiasi momento. Per gli accessi salvati prima che fossero disponibili gli account compare **Lavoro o personale?** finché non ne scegli uno. Se cambi la categoria di un accesso usato da un’attività, questa te lo chiederà di nuovo.

**Importa** importa gli accessi da un gestore di password. Scegline uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: la pagina di esportazione si apre nel browser della tua Machine, direttamente nella finestra di dialogo, come avviene con il pulsante **Fallo** di un’attività. Accedi e la tua Machine farà clic per avviare l’esportazione. Una riga indica cosa devi fare, ad esempio inserire la password principale. LastPass invia un link per confermare l’esportazione: la tua Machine avvia la procedura una volta e apre il link quando l’email arriva in una casella di posta collegata entro 10 minuti. Altrimenti ti chiede di confermare e ripetere l’esportazione. Sul telefono, la visualizzazione si ingrandisce nel punto in cui devi digitare. Se la pagina è diversa dal previsto, vengono invece mostrati i passaggi da completare manualmente. La tua Machine acquisisce il file, lo legge una volta e lo elimina.
- **1Password**: esporta un CSV dall’app 1Password su un computer, poi seleziona il file. Se `op` di 1Password è collegato alla tua Machine, i dati vengono letti da lì (lo stesso vale per `lpass` di LastPass).
- **Da un file esportato**: un CSV esportato da 1Password, LastPass, Bitwarden o Chrome. Eliminalo quando hai finito.

Poi seleziona gli accessi da conservare. La tua Machine non accede mai al posto tuo al gestore di password, non digita né legge la password principale e non mostra la pagina all’assistente: inserisci tu la password direttamente nella pagina.

Un accesso salvato viene usato solo per il suo indirizzo web: stesso sito, `https` e porta. Non per un indirizzo simile o per un altro sottodominio.

## Controlli

**Controlli** mostra come la tua Machine legge i contenuti in arrivo: i controlli recenti e cosa ha trovato ciascuno. Vedi [Niente attività nuove](reviews-paused.md).

Ogni connessione ha un articolo dedicato in questa sezione, con i contenuti che legge e quelli che può inviare.
