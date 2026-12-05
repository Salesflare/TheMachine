---
title: Connessioni
area: connections
summary: Tutte le tue fonti in un unico posto: come stanno andando, come aggiungerne una o disconnetterla.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: f500a88455b30ef0
---
## Come stanno andando

La scheda **Connessioni** elenca le tue fonti per tipo, con **Accessi** e **Controlli** sotto una linea. Sul telefono, tocca un tipo per aprirlo e **Connessioni** per tornare indietro. Si apre per prima la fonte di un tipo che richiede il tuo intervento. Ogni fonte è una riga che mostra come sta andando (Connessa, In attesa della prima sincronizzazione, Riconnessione automatica o Serve il tuo aiuto) e cosa ha ricevuto di recente. Tocca la riga per aprire la scheda della fonte e **Dettagli**.

Una sincronizzazione non riuscita, a cui una successiva ha rimediato, appare in grigio. Viene segnalato come problema solo un errore ancora recente, con l’indicazione di quando verrà fatto un nuovo tentativo.

I conteggi mostrano tutto ciò che la fonte ha acquisito, compresa la [cronologia](history.md), ciò che è arrivato nelle ultime 24 ore e ciò che non è ancora stato controllato. Per un calendario, il conteggio indica gli eventi.

Ogni fonte prende il nome dal relativo account, così come lo mostra il servizio: il tuo indirizzo, un profilo X, un’area di lavoro Slack o la persona a cui appartiene Signal o Telegram. Sotto il nome viene indicato prima **Lavoro** o **Personale**, poi l’indirizzo o il nome utente, se non è già indicato nel nome. Se due fonti dello stesso tipo hanno lo stesso nome, viene indicato anche ciò che le distingue, per esempio Slack o X, oppure l’indirizzo dell’area di lavoro.

Ogni fonte indica anche in una riga cosa acquisisce e, se può eseguire azioni, che lo farà solo dopo che avrai premuto **Invia** o dato l’OK.

## Aggiungere una fonte

Apri un tipo (**Email**, **Calendario**, **Chat**, **Riunioni**, **Documenti e file**, **Clienti**, **Progetti e attività**, **Codice**, **Altro**) e scegli una fonte sotto **Aggiungine un altro**, oppure sotto l’elenco se non ce n’è ancora nessuna collegata. In fondo trovi un’opzione generica: **Altra email** sotto Email, **Link del calendario (ICS)** e **Altro calendario** sotto Calendario. Exchange Server legge le riunioni, quindi si trova sotto Calendario.

Ogni tipo offre solo le proprie fonti. Su una Machine ospitata, **Email** include anche **Collega Google**, **Collega Microsoft** e **Collega un’altra email**. In fondo a ogni tipo trovi **Manca una fonte? Chiedila.** Quando è aperto il modulo di una fonte, vengono mostrati solo il modulo e **Indietro**.

**Suggerito per te** appare in cima a **Connessioni** quando la tua Machine rileva un motivo per aggiungere una fonte. Il motivo viene indicato in una riga: email da Stripe, riunioni Zoom nel calendario, messaggi con link a Google Docs o una configurazione non completata. La fonte resta anche nel suo gruppo, contrassegnata come **Suggerito**. La tua Machine controlla queste informazioni al suo interno: non esce nulla dalla Machine. Una fonte collegata non viene mai suggerita.

Microsoft Teams appare due volte: sotto **Chat** per le chat e sotto **Riunioni** come **Riunioni Teams** per gli appunti delle riunioni. Entrambe usano lo stesso accesso Microsoft, quindi collegandone una si collega anche l’altra.

L’elenco indica se hai già collegato una fonte e mostra il relativo account. Selezionala per aggiungerne un’altra accanto: il modulo lo indica e include un link a quella già collegata.

Inserisci i dati richiesti, come una chiave o un indirizzo, scegli **Lavoro** con il nome dell’azienda oppure **Personale** (per email e calendari ti viene chiesto solo se l’indirizzo non basta a stabilirlo), poi premi **Collega**. Per siti come LinkedIn o X, si apre la pagina di accesso nel browser della tua Machine e, una volta effettuato l’accesso, la procedura continua da sola. GitHub, WhatsApp e Codex mostrano un codice da inserire; per le chat Telegram e Signal mostrano un codice QR da scansionare.

**Annulla** interrompe l’aggiunta. Hai chiuso prima di completarla? Riapri **Connessioni** su qualsiasi dispositivo e riprenderai dal passaggio in cui eri rimasto. Una volta collegata, la tua Machine inizia subito a leggerla e mostra l’avanzamento della prima sincronizzazione.

Su una Machine ospitata, le fonti con una propria procedura di accesso si collegano qui: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Scegli **Lavoro** o **Personale** e premi il pulsante di accesso, per esempio **Accedi con Google**. Tornerai a questo modulo, che mostrerà com’è andata. Anche GitHub, WhatsApp, Codex, le chat Telegram e il tuo telefono Android mostrano qui il codice.

Sul tuo computer, le stesse fonti si collegano dopo aver abbinato la tua Machine al tuo account: la prima volta, premi **Abbina questa Machine**. Alcune offrono anche un altro metodo, come la tua app o una chiave.

**Riconnetti** su una fonte e in **Serve il tuo intervento** apre lo stesso modulo. Sul tuo computer, `assistant connect` fa lo stesso da terminale.

## Lavoro o personale

Ogni fonte è considerata di lavoro (per un’azienda che indichi) o personale. Puoi cambiare questa impostazione da **Dettagli**: il menu elenca le tue aziende, **Personale** e **Lavoro, un’altra azienda…**. **Dedotto** indica che la tua Machine ha scelto l’opzione in base all’indirizzo. Le attività di lavoro aspettano i tuoi giorni lavorativi.

Per le email e i calendari Google e Microsoft, l’impostazione viene dedotta dall’indirizzo quando è chiaro: un provider di posta come Gmail o Outlook.com indica Personale, il dominio del tuo team indica Lavoro. Altrimenti ti viene chiesto una volta, subito dopo l’accesso. **Cambia** ti permette di scegliere. Se in seguito le email indicano l’altra opzione, l’attività **Sfrutta al meglio The Machine** ti chiede una volta se vuoi cambiarla.

## Funzionalità

Una fonte può acquisire informazioni (che diventano attività), eseguire azioni per le tue attività (leggere un documento, inviare o rispondere a qualcosa, oppure modificarlo dopo la tua conferma) o fare entrambe le cose. In **Dettagli** trovi un interruttore per ciascuna funzionalità, descritta con le parole usate dalla fonte:

- Email: **Leggere le email** e **Inviare email previa approvazione**.
- Google Calendar: **Leggere gli eventi** e **Aggiungere e modificare eventi previa approvazione**.
- Chat: **Inviare messaggi previa approvazione**. Intercom: **Inviare risposte previa approvazione**.
- Docs e Notion: **Leggere commenti e condivisioni** (Notion: **Leggere commenti e menzioni**) e **Aprire documenti e apportare modifiche previa approvazione** (Notion: **Aprire pagine e apportare modifiche previa approvazione**).
- Linear: **Leggere le segnalazioni** e **Aggiungere e aggiornare segnalazioni previa approvazione**.
- Todoist, Microsoft To Do e Google Tasks: **Aggiungere e chiudere compiti**.
- Obsidian: **Modificare note previa approvazione**.

Un interruttore resta sempre attivo. Per disattivare entrambe le funzionalità, disconnetti la fonte. Chat, app per le attività e Obsidian hanno solo il secondo interruttore: tutto ciò che acquisiscono viene sempre importato.

Se il primo interruttore è disattivato, la fonte non si sincronizza. Se è disattivato il secondo, la tua Machine non legge, prepara bozze né modifica nulla tramite la fonte. In Obsidian, **Modificare note previa approvazione** è disattivato finché non lo attivi.

## Rimuovere una fonte

Apri la fonte, seleziona **Dettagli**, poi **Disconnetti**. La fonte smette di leggere. Ciò che ha già acquisito resta. Su una Machine ospitata, per una fonte il cui accesso è gestito dalla pagina di configurazione (Google, Microsoft, Google Meet, Slack, Zoom, Stripe e Salesforce), appare **Disconnetti ↗**, che apre la pagina di configurazione.

**Disconnesso di recente** elenca gli account Google, Microsoft, Zoom, Slack, Stripe e Salesforce che hai rimosso negli ultimi 30 giorni, indicando quando. Finché il servizio non conferma la disconnessione, appare In attesa e la Machine continua a riprovare. Un account Google appare una sola volta, anche se Google Meet o Docs aveva un proprio accesso. Ogni account appare sotto il proprio tipo: un account Google o Microsoft sotto **Email**, Slack sotto **Chat**.

## Accessi salvati

Per siti come LinkedIn o X, seleziona **Salva per la prossima volta** quando accedi. A quel punto **Accessi** li elenca e, quando un sito disconnette la tua Machine, puoi accedere di nuovo con un tocco. Le password restano crittografate sulla tua Machine. **Dimentica** rimuove un accesso.

Un sito può avere più account, per esempio **Lavoro** e **Personale**. **Salva come** propone come opzione iniziale quella indicata nell’attività, mentre **Altro nome…** ti permette di scegliere un nome. Un’attività accede con l’account più adatto. Se non è chiaro quale usare, una finestra di dialogo ti chiede una volta quale scegliere e ricorda la selezione per quell’attività.

**Accessi** elenca ogni sito una sola volta, con gli account sottostanti: il nome utente e un menu con la relativa categoria. Puoi cambiarla in qualsiasi momento da lì. Per gli accessi salvati prima che fossero disponibili gli account, appare **Lavoro o personale?** finché non ne scegli uno. Dopo aver cambiato la categoria di un accesso, le attività che lo usavano chiederanno di nuovo quale account usare.

**Importa** importa gli accessi da un gestore di password. Scegline uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: la pagina di esportazione si apre nel browser della tua Machine, direttamente nella finestra di dialogo, come quando esegui **Fallo** per un’attività. Accedi e la tua Machine avvia l’esportazione. Una riga indica cosa devi ancora fare, per esempio inserire la password principale. LastPass invia un link per confermare l’esportazione: la tua Machine avvia la procedura una volta e apre il link da sola quando l’email arriva a una casella collegata entro 10 minuti. Altrimenti ti chiede di confermare e ripetere l’esportazione. Sul telefono, la visualizzazione si ingrandisce nel punto in cui devi digitare. Se la pagina non è come previsto, vengono mostrate le istruzioni per completare la procedura manualmente. La tua Machine recupera il file, lo legge una volta e lo elimina.
- **1Password**: esporta un CSV dall’app 1Password su un computer, poi seleziona il file. Se `op` di 1Password è collegato sulla tua Machine, la Machine importa gli accessi da lì (lo stesso vale per `lpass` di LastPass).
- **Da un file esportato**: un CSV da 1Password, LastPass, Bitwarden o Chrome. Eliminalo una volta finito.

Poi seleziona gli accessi da conservare. La tua Machine non accede mai al gestore di password al posto tuo, non inserisce né legge la password principale e non mostra la pagina all’assistente: inserisci tu la password nella pagina.

Un accesso salvato viene usato solo per il suo indirizzo web: lo stesso sito, `https` e la stessa porta. Non viene usato per un indirizzo simile o per un altro sottodominio.

## Controlli

**Controlli** mostra come la tua Machine legge ciò che riceve: i controlli recenti e ciò che ognuno ha trovato. Consulta [Niente attività nuove](reviews-paused.md).

Ogni connessione ha una pagina dedicata in questa sezione, che spiega cosa legge e cosa può inviare.
