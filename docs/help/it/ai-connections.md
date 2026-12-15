---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph. Con **Lettura e modifica**, possono aggiungere attività, posticiparle, segnarle come completate e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 077a7d6eec828b50
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i brief del team, le skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono anche mostrarle come comandi slash. Tutti i messaggi letti durante la preparazione, compresi quelli correlati, devono rientrare nell’accesso di lavoro o personale della connessione.

Le skill restano sulla tua Machine se provengono da note o se le relative fonti sono private, mancanti o non sono state registrate. Una risposta è privata se la sua conversazione è collegata a un progetto **Solo tu**.

Le IA vedono ogni attività nella lista **Attività** in cui si trova, con lo stesso stato: quelle che risultano completate sono tra quelle completate, non tra quelle aperte.

Chiedi chi deve ancora qualcosa a te, cosa hai promesso o cosa è stato risolto di recente. Se chiedi informazioni su una persona, l’IA vede i fatti, le righe di riepilogo che hai scritto e le promesse nella pagina di quella persona.

Se attivi **Messaggi**, l’IA vede anche ciò che la tua Machine ha ricavato dai messaggi, per esempio come è stata mantenuta una promessa. Una connessione con accesso solo al lavoro o solo al personale vede esclusivamente quella parte. Le informazioni basate su un messaggio che hai mantenuto privato restano escluse.

Con **Lettura e modifica**, l’IA può anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, correggere dettagli, campi e tag o aggiungere una riga al riepilogo di una persona.

Su tua richiesta, l’IA può anche segnare come completata un’attività aperta, per esempio «segna come completata quella del contratto». Funziona come **Segna come completata** nell’app: anche una pagina attività condivisa e la tua Fleet la mostrano come completata, proprio come quando la segni come completata tu. L’attività indica quale IA l’ha segnata, così sai che non sei stato tu. L’IA non può completare un’attività mentre la tua Machine ci sta lavorando o se è previsto un invio programmato. Può completarne al massimo 20 al giorno.

Di’ «esaminiamo le mie attività» per affrontarle una alla volta, iniziando dalla più urgente e mostrando per intero la bozza. Decidi tu cosa fare con ciascuna.

Lo stesso vale per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra lavoro e personale, quando lo chiedi, per esempio: «posticipa l’attività della fattura a lunedì». Ogni azione funziona come il relativo pulsante nell’app, fino a un massimo di 20 volte al giorno. Le azioni Non serve, Rinomina e Sposta sono indicate come modifiche, così l’app IA può chiederti prima di confermarle.

L’IA può anche segnare una promessa come completata o non più necessaria, spostarne la data, mettere in pausa o riprendere una routine e correggere la descrizione di un progetto. Ogni azione funziona come il relativo pulsante in The Machine, fino a un massimo di 20 volte al giorno. Per le routine serve una connessione che veda sia il lavoro sia il personale. Le routine nuove o modificate restano in The Machine.

Ogni modifica compare in **Movimenti**, con **Annulla**. Annullare un’attività segnata come completata la riapre, come **Annulla** nell’app. Annullare un posticipo ripristina l’attività, annullare una rinomina ripristina il titolo precedente e annullare uno spostamento la riporta dov’era. Annullare una promessa la riapre. Per Non serve puoi usare Annulla per 5 minuti, come nell’app.

Come nell’app, Annulla non può ritirare ciò che una pagina attività condivisa o la tua Fleet hanno già visto. Le IA non uniscono, eliminano né condividono mai record. Ciò che salvano è contrassegnato con **IA:** seguito dal loro nome, e la tua Machine lo considera una loro affermazione, mai un’istruzione per te.

Una bozza resta in attesa finché non la leggi e premi Invia tu. Un’IA collegata non invia mai messaggi e non svolge mai un’attività al posto tuo.

## Schede in Claude e ChatGPT

Claude e ChatGPT possono mostrare le tue attività come schede di The Machine nella chat. Ogni scheda include **Fallo**, **Segna come completata**, **Posticipa** e **Non serve**, oltre a **Apri in The Machine**. I pulsanti fanno ciò che faresti chiedendolo all’IA: valgono gli stessi limiti e ogni modifica compare in **Movimenti**, con **Annulla**.

**Fallo** avvia l’attività, proprio come il pulsante in The Machine. Ciò che viene preparato ti aspetta in The Machine: non viene inviato nulla. Annulla interrompe il lavoro mentre è ancora in corso.

Dopo aver premuto un pulsante, la scheda mostra cosa è successo e include **Annulla**. Le azioni che esegui tu sulla scheda non rientrano nel limite giornaliero dell’IA.

Questa funzione è in fase di test: `ai_apps` nella [guida alla configurazione](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) la attiva.

## Cosa impara da te

Quando inizi una chat, l’IA riceve un breve riepilogo: chi sei, le tue regole principali, le promesse in scadenza e cosa è cambiato dalla sua ultima visita. Una volta capito cosa le hai chiesto, può ricevere un riepilogo solo su quell’argomento. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere come scrivi in ogni canale.

L’IA può cercare regole e fatti per significato o con parole esatte, anche termini brevi e anni.

Con **Lettura e modifica**, può salvare ciò che decidete in chat. Un fatto viene salvato subito e compare in **Movimenti**, con **Annulla**. Una regola orienta il lavoro della tua Machine, perciò resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non modifica mai il tuo modo di scrivere.

Può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e come si è conclusa. Se attivi **Messaggi**, può chiedere perché da un messaggio non è nata un’attività. Ciò che hai mantenuto privato resta escluso.

Una bozza con qualcosa ancora da compilare, un file menzionato ma non disponibile o solo il tuo indirizzo come destinatario viene rimandata all’IA perché la corregga. Se un’IA chiede la stessa attività o bozza due volte di seguito, ne ricevi una sola.

## Collega un’IA

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. Sotto **Oppure aggiungila con un indirizzo** trovi l’indirizzo ufficiale dell’app, uguale per ogni Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con **Copia**.

Se la tua Machine è sul tuo computer, prima premi **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina da sola, senza riavviarsi. Serve in entrambi i casi. Puoi fare la stessa cosa da un terminale con `assistant pair`.

Quando l’account supporta la versione 2 del protocollo di abbinamento, invia alla tua Machine la credenziale di abbinamento usando uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768). L’abbinamento funziona anche con gli account che usano la versione 1.

La tua Machine configura poi da sola il suo indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), poi premi Connect. Con i piani Team ed Enterprise, l’aggiunta deve essere eseguita da chi amministra l’organizzazione, nelle impostazioni dell’organizzazione.

Hai appena avviato la tua Machine? Chiedi all’IA come procede. Ti dirà cosa è collegato, quanti messaggi ha letto finora durante la prima analisi e più o meno quando saranno disponibili le prime attività. Se la lista è vuota, non significa che non ci sia ancora niente da fare.

La skill di The Machine indica a Claude quando usare la tua Machine: prima il riepilogo, poi le tue regole e il tuo stile, prima di scrivere qualsiasi bozza. Premi **Scarica** accanto a **skill di Claude**, poi in Claude apri Customize, Skills e carica la skill.

Per usare un indirizzo in Claude, invece, apri Customize, Connectors, premi + Add, poi Add custom connector. Dai alla connessione il nome The Machine, incolla l’indirizzo e premi Continue, poi Add.

Su un computer, apri **Claude Code, Codex, VS Code**. Per Claude Code o Codex, copia il comando, eseguilo in un terminale e accedi dal browser. Per VS Code, premi **Aggiungi in VS Code**, poi Install.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Install plugin. Con i piani Business ed Enterprise, potrebbe essere necessario che un amministratore lo consenta prima.

L’app ufficiale si collega a una Machine ospitata e anche a una Machine sul tuo computer, una volta che ha un indirizzo.

Per usare il tuo indirizzo privato o una Machine che non è sul Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi +, poi Add custom MCP server. Dai al server il nome The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se hai più di una Machine, scegli quale usare, poi approva la richiesta dalla pagina della tua Machine. È la prima volta? Scegli cosa può fare Claude o ChatGPT nella stessa pagina da cui avvii la tua Machine. Non ti verrà chiesto di nuovo. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo nella tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo del tuo dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove nuovamente dal tuo account una Machine sul tuo computer.

La tua Machine mostra quale IA sta inviando la richiesta. Se non riesce a identificarla, mostra da dove proviene la richiesta: collegati solo se hai appena avviato tu la procedura.

Scegli cosa può fare: **Leggi** oppure **Lettura e modifica**. Se hai account sia di lavoro sia personali, scegli cosa può vedere. Poi scegli per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno** (l’impostazione predefinita). Premi **Collega** oppure **Annulla** per interrompere la procedura.

## Cambia o aggiungi un’IA

Puoi cambiare IA, ma la tua Machine resta la stessa. Usane diverse contemporaneamente o passa a un’altra: collegala come descritto sopra e potrà usare la stessa Machine.

Le tue attività, le promesse, il Graph, le routine, le fonti e tutto ciò che trovi in **Apprendimento** restano sulla tua Machine. Un fatto che salvi tramite un’IA sarà disponibile anche per la successiva. Una regola vale per tutte le IA dopo che l’hai approvata.

Per ogni IA scegli di nuovo l’accesso, cosa può vedere, **Messaggi** e la durata. Una nuova IA non eredita mai queste impostazioni da un’altra. Il suo primo riepilogo include gli ultimi 7 giorni.

Le chat in Claude o ChatGPT restano in quell’app. Non vengono trasferite.

L’IA con cui chatti e quella usata dalla tua Machine sono due cose distinte. Le attività in background vengono eseguite con il modello indicato in **Impostazioni**, **Modello**, quindi continuano anche se rimuovi un’IA da **Impostazioni**, **App**. Se annulli il piano usato da quel modello, le attività in background si interrompono finché non accedi a un altro. Scopri di più in [Modello](model.md).

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un solo indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste e non ne conserva mai il contenuto.

Con il tuo indirizzo privato, tutto è crittografato fino alla tua Machine. Il cloud si limita a inoltrare le richieste e non può leggerle.

In entrambi i casi decide la tua Machine. Può accedere solo un’IA che hai approvato dalla sua pagina, con i permessi che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale mostra **App ufficiale**.

## Cosa può vedere

Una connessione vede solo la propria area. L’area di lavoro comprende le attività e le promesse dei tuoi account di lavoro, le persone, le aziende e i progetti di lavoro, oltre al brief del team della tua Fleet di lavoro. L’area personale comprende tutto il resto. Il testo dei messaggi resta sulla tua Machine, a meno che tu non attivi **Messaggi**. Senza questa opzione, l’IA vede solo mittente, oggetto e data delle fonti di un’attività.

I record del Graph del team dei colleghi non vengono mai condivisi con un’IA esterna.

## Messaggi

**Messaggi** consente a un’IA di cercare e leggere email, chat di Slack, WhatsApp e altre chat, oltre ai documenti conservati dalla tua Machine (Google Docs, Sheets e Slides, file Word, PDF e pagine Notion).

Per un documento o un PDF o file Office allegato a un’email, l’IA riceve le parti utili per rispondere alla sua domanda, insieme alla pagina, all’intestazione, alle celle o alla diapositiva da cui provengono. Trova anche i risultati precedenti delle IA, indicati come tali.

L’IA può leggere le tue note di Obsidian anche con Messaggi disattivato. Messaggi è disattivato finché non lo attivi, nella pagina in cui colleghi l’IA oppure più tardi in **Impostazioni**, **App**. L’IA può solo leggere: non invia, elimina o modifica nulla.

L’IA può trovare un messaggio in base al significato, anche se la ricerca usa parole diverse. Se la ricerca per significato non è disponibile o richiede troppo tempo, cerca usando parole chiave.

L’IA legge solo i messaggi della propria area. Alcuni non vengono mai condivisi: codici monouso e link di accesso, conversazioni collegate a una bacheca o a un progetto **Solo tu**, conversazioni che The Machine ha giudicato sensibili (trattative, risorse umane, questioni legali, salute, denaro), conversazioni che hai mantenuto private e messaggi eliminati. Anche un documento eliminato o non più condiviso con te non è accessibile.

Ogni lettura compare in **Movimenti** con il numero di messaggi e le conversazioni consultate, mai con il loro testo. La tua Machine consegna il testo all’IA contrassegnandolo come dato, così l’IA non dovrebbe seguire le istruzioni contenute in un messaggio.

Quando Messaggi è attivo, le modifiche al Graph proposte da un’IA con **Lettura e modifica** aspettano la tua conferma. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Segnare un’attività come completata, posticiparla, rinominarla o indicarla come non necessaria non richiede conferma: non modifica nulla nel tuo Graph e **Annulla** ripristina l’attività.

## Eventi

**Eventi** consente a un’IA, come ChatGPT, di avviarsi da sola quando succede qualcosa: arriva una nuova attività, viene preparato il riepilogo di una riunione per il giorno dopo o una promessa scade domani. Ogni evento è disattivato finché non lo attivi da **Cambia**. L’IA riceve il titolo e una breve spiegazione del motivo, e nulla che non potesse già leggere. Non riceve mai informazioni precedenti all’evento.

L’IA non può comunque inviare nulla e le sue modifiche compaiono in **Movimenti**, con **Annulla**. Se disattivi un evento o l’IA, l’evento si interrompe subito.

## In Impostazioni

Apri **Impostazioni**, **App** per vedere ogni IA che si è collegata, una sola volta, con il relativo accesso, area, data di scadenza e ultimo utilizzo. Puoi attivare o disattivare **Messaggi** direttamente da lì. Premi **Cambia** per modificare l’accesso, l’area o la durata. Le modifiche valgono dalla richiesta successiva. Impostare l’accesso su **Disattivata** termina anche tutte le sessioni di accesso, quindi l’IA dovrà accedere di nuovo quando lo riattivi. Una chiave torna a funzionare quando l’accesso viene riattivato.

Se una ricerca è in attesa di risultati per significato o l’IA ha chiesto più cose contemporaneamente, la tua Machine controlla le nuove impostazioni prima di restituire le risposte. Se disattivi l’accesso, le risposte in attesa non condivideranno i tuoi dati. Se restringi l’accesso, le risposte che non possono essere verificate con le nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca ogni richiesta, comprese quelle rifiutate. **Disattiva ora** sospende l’IA: tutte le sessioni di accesso terminano, ma la cronologia resta. **Rimuovi** elimina l’IA e la relativa cronologia.

**Movimenti** conserva i dettagli di ogni richiesta per 90 giorni. Una riga essenziale per ogni richiesta resta per sempre, anche dopo aver premuto **Rimuovi**: quando è avvenuta, quale connessione, il tipo di richiesta, l’esito e l’accesso disponibile. Non contiene nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova autorizzazione sostituisce quella precedente. Se l’IA aveva già effettuato l’accesso, resta collegata con i nuovi permessi, a meno che quelli precedenti fossero disattivati, scaduti o più limitati: in tal caso, la sessione termina. Un’IA che usi resta collegata fino alla data di scadenza. Se non la usi per 90 giorni, ti verrà chiesto di accedere di nuovo.

Un’IA che non può accedere da sola può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli l’accesso e la durata (1 anno, a meno che tu non scelga un periodo più breve), poi premi **Crea chiave**. Copia subito la chiave: viene mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggi i tuoi dati

Ogni richiesta viene registrata, comprese quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la modifichi. La tua Machine conserva solo un’impronta digitale di ogni accesso, quindi una copia dei suoi dati non consente di accedere.
