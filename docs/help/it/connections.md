---
title: Connessioni
area: connections
summary: Le tue fonti in un unico posto: controlla come funzionano, aggiungine una o disconnettila.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: b7398ec52b046278
---
## Come funzionano

La scheda **Connessioni** elenca le tue fonti per categoria, con **Accessi** e **Controlli** sotto una linea. Sul telefono, tocca una categoria per aprirla e **Connessioni** per tornare indietro. Si apre per prima la categoria con una fonte che richiede il tuo intervento. Ogni fonte è una riga: mostra come funziona (Connessa, In attesa della prima sincronizzazione, Riconnessione automatica o Serve il tuo intervento) e cosa ha ricevuto di recente. Tocca la riga per aprire la scheda della fonte e **Dettagli**.

Una sincronizzazione non riuscita, a cui una successiva ha rimediato, è mostrata in grigio. Viene segnalata come problema solo l’ultima sincronizzazione, se non è riuscita, insieme all’ora del prossimo tentativo.

I conteggi mostrano tutto ciò che la fonte ha importato, inclusa la [cronologia](history.md), ciò che è arrivato nelle ultime 24 ore e ciò che non è ancora stato controllato. Per un calendario, il conteggio indica gli eventi.

Ogni fonte prende il nome dal suo account, come lo chiama il servizio: il tuo indirizzo, un profilo X, un’area di lavoro Slack o la persona a cui appartiene su Signal o Telegram. Sotto il nome trovi prima **Lavoro** o **Personale**, più l’indirizzo o il nome utente se non è già indicato. Se due fonti dello stesso tipo hanno lo stesso nome, viene indicato anche ciò che le distingue, come Slack o X, oppure l’indirizzo dell’area di lavoro.

Ogni fonte indica inoltre, in una riga, cosa importa e, se può eseguire azioni, specifica che lo fa solo dopo che premi **Invia** o dai l’approvazione.

## Aggiungere una fonte

Apri una categoria (**Email**, **Calendario**, **Chat**, **Riunioni**, **Documenti e file**, **Clienti**, **Progetti e attività**, **Codice**, **Altro**) e scegli una fonte sotto **Aggiungine un altro**, oppure sotto l’elenco se non ne hai ancora collegate. In fondo trovi un’opzione per ogni caso: **Altra email** sotto Email, **Link del calendario (ICS)** e **Altro calendario** sotto Calendario. Exchange Server importa le riunioni, quindi si trova sotto Calendario.

Ogni categoria propone solo le proprie fonti. Su una Machine ospitata, **Email** include anche **Collega Google**, **Collega Microsoft** e **Collega un’altra email**. In fondo a ogni categoria trovi **Ti manca una fonte? Chiedila.** Quando il modulo di una fonte è aperto, vengono mostrati solo il modulo e **Indietro**.

**Suggerito per te** compare in cima a **Connessioni** quando la tua Machine rileva un motivo per aggiungere una fonte. Il motivo è indicato in una riga: email da Stripe, riunioni Zoom nel calendario, messaggi con link a Google Docs o una configurazione non completata. La fonte resta anche nel suo gruppo, contrassegnata come **Suggerito**. Questi dati vengono conteggiati sulla tua Machine, senza che nulla venga condiviso. Una fonte già collegata non viene mai suggerita.

Microsoft Teams compare due volte: sotto **Chat** per le chat e sotto **Riunioni** come **Riunioni Teams** per gli appunti delle riunioni. Entrambe usano lo stesso accesso Microsoft, quindi collegandone una colleghi anche l’altra.

Se una fonte è già collegata, l’elenco lo indica insieme al suo account. Selezionala per aggiungerne un’altra accanto: il modulo lo specifica e include un link a quella già collegata.

Inserisci i dati richiesti, come una chiave o un indirizzo, scegli **Lavoro** con il nome dell’azienda o **Personale** (per email e calendari, la scelta viene chiesta solo se l’indirizzo non è sufficiente) e premi **Collega**. Per siti come LinkedIn o X, si apre la pagina di accesso nel browser della tua Machine e, dopo l’accesso, la procedura continua da sola. GitHub, WhatsApp e Codex mostrano un codice da inserire; per le chat Telegram e Signal viene mostrato un codice QR da scansionare.

**Annulla** interrompe l’aggiunta. Hai chiuso prima di completarla? Riapri **Connessioni** da qualsiasi dispositivo: la procedura riprenderà dal passaggio in cui ti eri fermato. Una volta collegata, la tua Machine inizia subito a leggerla e mostra lo stato della prima sincronizzazione.

Su una Machine ospitata, le fonti con una propria procedura di accesso si collegano direttamente qui: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Scegli **Lavoro** o **Personale** e premi il pulsante di accesso, per esempio **Accedi con Google**. Tornerai a questo modulo, che mostra l’esito. Qui vengono mostrati anche i codici per GitHub, WhatsApp, Codex, le chat Telegram e il tuo telefono Android.

Sul tuo computer, le stesse fonti consentono l’accesso una volta associata la tua Machine al tuo account: la prima volta, premi **Abbina questa Machine**. Alcune offrono anche un altro metodo, per esempio un’app personale o una chiave.

**Riconnetti**, sulla fonte o in **Serve il tuo intervento**, apre lo stesso modulo. Sul tuo computer, `assistant connect` fa la stessa cosa da terminale.

## Lavoro o personale

Ogni fonte è classificata come lavoro (per un’azienda che indichi) o personale. Puoi cambiare la classificazione in **Dettagli**: il menu mostra ciascuna delle tue aziende, **Personale** e **Lavoro, un’altra azienda…**. **Dedotto** indica che la tua Machine ha scelto la categoria in base all’indirizzo. Le attività di lavoro aspettano i tuoi giorni lavorativi.

Per le email e i calendari Google e Microsoft, la categoria viene dedotta dall’indirizzo quando è chiaro: un provider email come Gmail o Outlook.com è Personale, mentre il dominio della tua azienda è Lavoro. Altrimenti, ti viene chiesto di scegliere una volta, subito dopo l’accesso. **Cambia** ti permette di impostarla. Se in seguito le email indicano l’altra categoria, l’attività **Sfrutta al meglio The Machine** ti chiederà una volta se vuoi cambiarla.

## Funzionalità

Una fonte può importare contenuti (che diventano attività), eseguire azioni per le tue attività (leggere un documento, inviare o modificare qualcosa dopo la tua approvazione) oppure fare entrambe le cose. In **Dettagli** trovi un interruttore per ogni funzionalità, con le diciture specifiche della fonte:

- Email: **Leggere le email** e **Inviare email previa approvazione**.
- Google Calendar: **Leggere gli eventi** e **Aggiungere e modificare eventi previa approvazione**.
- Chat: **Inviare messaggi previa approvazione**. Intercom: **Inviare risposte previa approvazione**.
- Documenti e Notion: **Leggere commenti e condivisioni** (Notion: **Leggi pagine e commenti**) e **Aprire documenti e apportare modifiche previa approvazione** (Notion: **Aprire pagine e apportare modifiche previa approvazione**).
- Linear: **Leggere le segnalazioni** e **Aggiungere e aggiornare segnalazioni previa approvazione**.
- Todoist, Microsoft To Do e Google Tasks: **Aggiungere e chiudere compiti**.
- Obsidian: **Modificare note previa approvazione**.

Un interruttore resta sempre attivo: per interrompere entrambe le funzionalità, disconnetti la fonte. Chat, app per attività e Obsidian hanno solo il secondo interruttore: tutto ciò che importano viene sempre importato.

Se disattivi il primo interruttore, la fonte non si sincronizza. Se disattivi il secondo, la tua Machine non legge, crea bozze o modifica mai nulla tramite quella fonte. In Obsidian, **Modificare note previa approvazione** è disattivato finché non lo attivi.

## Rimuovere una fonte

Apri la fonte, poi **Dettagli** e **Disconnetti**. La fonte smette di essere letta. I contenuti già importati restano. Su una Machine ospitata, per le fonti il cui accesso è gestito dalla pagina di configurazione (Google, Microsoft, Google Meet, Slack, Zoom, Stripe e Salesforce) compare **Disconnetti ↗**, che apre la pagina di configurazione.

**Disconnesso di recente** elenca gli account Google, Microsoft, Zoom, Slack, Stripe e Salesforce rimossi negli ultimi 30 giorni, con la data. Finché il servizio non conferma, viene indicato che l’operazione è in sospeso e la Machine continua a riprovare. Un account Google viene mostrato una sola volta, anche quando Google Meet o Docs avevano un proprio accesso. Ogni account compare sotto la categoria corrispondente: un account Google o Microsoft sotto **Email**, Slack sotto **Chat**.

## Accessi salvati

Per siti come LinkedIn o X, seleziona **Salva per la prossima volta** quando accedi. Gli account vengono poi elencati in **Accessi** e, quando un sito disconnette la tua Machine, puoi farla accedere di nuovo con un solo tocco. Le password restano cifrate sulla tua Machine. **Dimentica** rimuove un accesso.

Un sito può avere più account, per esempio **Lavoro** e **Personale**. **Salva come** propone inizialmente la categoria dell’attività, mentre **Altro nome…** ti permette di scegliere un nome. Per un’attività viene usato l’account più adatto. Se non è chiaro quale scegliere, una finestra di dialogo te lo chiede una volta e memorizza la scelta per quell’attività.

**Accessi** elenca ogni sito una volta, con i relativi account sotto: il nome utente e un menu con la categoria. Puoi cambiarla in qualsiasi momento. Gli accessi salvati prima che fossero disponibili gli account mostrano **Lavoro o personale?** finché non ne scegli una. Dopo aver cambiato la categoria, l’attività che usava quell’accesso ti chiederà di scegliere di nuovo.

**Importa** importa gli accessi da un gestore di password. Scegline uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: nel browser della tua Machine si apre la pagina di esportazione, visualizzata direttamente nella finestra di dialogo, come succede con **Fallo** per un’attività. Accedi lì e la tua Machine prosegue fino all’esportazione. Una riga indica cosa devi fare, per esempio inserire la password principale. LastPass invia per email un link per confermare l’esportazione: la tua Machine avvia la procedura una volta e apre il link quando l’email arriva a una casella collegata entro 10 minuti. In caso contrario, ti chiede di confermare ed esportare di nuovo. Sul telefono, la visualizzazione si ingrandisce nella zona in cui devi digitare. Se la pagina non è come previsto, vengono mostrate le istruzioni per completare l’operazione manualmente. La tua Machine importa il file, lo legge una volta e lo elimina.
- **1Password**: esporta un CSV dall’app 1Password su un computer, poi seleziona il file. Se `op` di 1Password ha effettuato l’accesso sulla tua Machine, questa importa i dati direttamente da lì (lo stesso vale per `lpass` di LastPass).
- **Da un file esportato**: un CSV esportato da 1Password, LastPass, Bitwarden o Chrome. Eliminalo quando hai finito.

Poi seleziona gli accessi da conservare. La tua Machine non accede mai al gestore di password al posto tuo, non digita né legge la password principale e non mostra la pagina all’assistente: inserisci la password direttamente nella pagina.

Un accesso salvato viene usato solo per il relativo indirizzo web: stesso sito, `https` e porta. Non viene usato per un indirizzo simile o per un altro sottodominio.

## Controlli

**Controlli** mostra come la tua Machine legge i contenuti in arrivo: i controlli recenti e cosa ha rilevato ciascuno. Vedi [Niente attività nuove](reviews-paused.md).

Ogni connessione ha un articolo dedicato in questa sezione, con i contenuti che legge e quelli che può inviare.
