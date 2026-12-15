---
title: Connetti altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph. Con Lettura e modifica possono anche aggiungere attività, posticiparle, segnarle come fatte e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: a1e8c5eb4103f9f8
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i briefing del team, le skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono anche mostrarle come comandi slash. Ogni messaggio letto durante la preparazione, compresi quelli correlati, deve rientrare nell’accesso Work o Personal della connessione.

Le skill restano sulla tua Machine se provengono da note o se le loro fonti sono private, mancanti o non registrate. Una risposta è privata se la relativa conversazione è collegata a un progetto **Solo tu**.

L’IA vede ogni attività nella lista **Attività** in cui compare, con lo stesso stato: quelle che sembrano completate sono tra quelle fatte, non tra quelle aperte.

Puoi chiedere chi deve ancora darti qualcosa, cosa hai promesso o cosa si è risolto di recente. Se chiedi di una persona, l’IA vede i fatti, le righe di riepilogo che hai scritto e le promesse nella pagina di quella persona.

Se attivi **Messaggi**, vede anche ciò che la tua Machine ha scritto a partire dai tuoi messaggi, per esempio come è stata mantenuta una promessa. Una connessione con accesso solo a Work o Personal vede solo quella parte. Le informazioni basate su un messaggio che hai mantenuto privato restano escluse.

Con **Lettura e modifica**, l’IA può anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, correggere dettagli, campi e tag oppure aggiungere una riga al riepilogo di una persona.

Se glielo chiedi, può anche segnare come fatta un’attività aperta, per esempio: «Segna come fatta quella del contratto». Funziona come **Segna come fatto** nell’app: anche una pagina attività condivisa e la tua Fleet la vedono come fatta, proprio come quando la segni tu. L’attività indica quale IA l’ha segnata, così sai che non sei stato tu. L’IA non può segnarla come fatta mentre la tua Machine ci sta lavorando o se è programmata per l’invio, e può farlo al massimo 20 volte al giorno.

Di’ «esaminiamo le mie attività» per affrontarle una alla volta, a partire dalla più urgente, con la bozza completa. Decidi tu cosa fare per ciascuna.

Lo stesso vale, se lo chiedi, per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra Work e Personal. Per esempio: «Posticipa quella della fattura a lunedì». Ognuna funziona come il relativo pulsante nell’app, fino a 20 volte al giorno. Le azioni Non serve, Rinomina e Sposta sono contrassegnate come modifiche, così l’app dell’IA può chiederti di confermarle prima.

L’IA può anche segnare una promessa come fatta o non necessaria, spostarne la data, mettere in pausa o riprendere una routine e correggere la descrizione di un progetto. Ogni azione funziona come il relativo pulsante in The Machine, fino a 20 volte al giorno. Per le routine serve una connessione che abbia accesso sia a Work sia a Personal. Le routine nuove o modificate restano in The Machine.

Ogni modifica compare in **Movimenti** con **Annulla**. Annullare un’attività segnata come fatta la riapre, come fa **Annulla** nell’app. Annullare un posticipo ripristina l’attività, annullare una rinomina ripristina il titolo precedente e annullare uno spostamento la riporta dov’era. Annullare una promessa la riapre. Per Non serve, puoi usare Annulla per 5 minuti, come nell’app.

Come nell’app, Annulla non ritira ciò che una pagina attività condivisa o la tua Fleet hanno già visto. L’IA non unisce, elimina né condivide mai record. Ciò che salva è contrassegnato con **IA:** e il suo nome; la tua Machine lo considera un’affermazione dell’IA, mai un’istruzione.

Una bozza resta in attesa finché non la leggi e premi tu stesso Invia. Un’IA connessa non invia mai messaggi e non svolge mai un’attività al posto tuo.

## Schede in Claude e ChatGPT

Claude e ChatGPT possono mostrare le tue attività nella chat sotto forma di schede di The Machine, con **Fallo**, **Segna come fatto**, **Posticipa** e **Non serve** su ciascuna, oltre a **Apri in The Machine**. Un pulsante fa la stessa cosa che chiedere all’IA: stessi limiti e ogni modifica compare in **Movimenti** con **Annulla**.

**Fallo** avvia l’attività come il pulsante in The Machine. Ciò che viene preparato ti aspetta in The Machine: non viene inviato nulla. Annulla interrompe l’operazione mentre è ancora in corso.

Questa funzione è in fase di test: `ai_apps` nella [guida alla configurazione](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) la attiva.

## Cosa impara da te

Quando inizia una chat, l’IA riceve un breve riepilogo: chi sei, le tue regole principali, le promesse in scadenza e cosa è cambiato dall’ultima volta. Quando sa cosa hai chiesto, può ricevere un riepilogo limitato a quell’argomento. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere il tuo modo di scrivere in ogni canale.

L’IA può cercare regole e fatti per significato o con parole esatte, anche termini brevi e anni.

Con **Lettura e modifica**, può salvare ciò che decidi in chat. Un fatto viene salvato subito e compare in **Movimenti** con **Annulla**. Una regola orienta il lavoro della tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non modifica mai il tuo modo di scrivere.

Può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e cosa ne è seguito. Se attivi **Messaggi**, può chiedere perché un messaggio non ha portato alla creazione di un’attività. Ciò che hai mantenuto privato resta escluso.

Una bozza con campi ancora da compilare, un file menzionato ma non disponibile o una bozza che riporta solo il tuo indirizzo viene rimandata all’IA perché la corregga. Se un’IA chiede due volte di seguito la stessa attività o bozza, ne ricevi una sola.

## Collega un’IA

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. In **Oppure aggiungila con un indirizzo** trovi l’unico indirizzo dell’app ufficiale valido per tutte le Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con **Copia**.

Se la tua Machine è sul tuo computer, prima premi **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina da sola, senza riavvio. Serve in entrambi i casi. Puoi fare la stessa cosa da un terminale con `assistant pair`.

Quando l’account supporta la versione 2 del protocollo di abbinamento, invia alla tua Machine le credenziali di abbinamento usando uno scambio di chiavi post-quantistico ibrido (X25519 + ML-KEM-768). L’abbinamento funziona anche con gli account che usano la versione 1.

La tua Machine configura poi da sola il proprio indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), quindi premi Connect. Con Team ed Enterprise, un proprietario deve aggiungerla nelle impostazioni dell’organizzazione.

Hai appena avviato la tua Machine? Chiedi all’IA come procede. Ti dirà cosa è collegato, quanti messaggi ha letto finora durante il primo controllo e quando dovrebbero essere pronte le prime attività. Se in quel momento la lista è vuota, non significa che non ci sia ancora nulla che richieda la tua attenzione.

La skill di The Machine spiega a Claude quando usare la tua Machine: prima il riepilogo, poi le tue regole e il tuo stile, prima di preparare qualsiasi bozza. Premi **Scarica** accanto a **skill di Claude**, poi in Claude apri Customize, Skills e caricala.

Per usare invece un indirizzo in Claude, apri Customize, Connectors, premi + Add, quindi Add custom connector. Dai alla connessione il nome The Machine, incolla l’indirizzo, premi Continue e poi Add.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), quindi premi Install plugin. Con Business ed Enterprise, potrebbe essere necessario che un amministratore la autorizzi prima.

L’app ufficiale si collega a una Machine ospitata e alla tua Machine sul tuo computer, una volta configurato il suo indirizzo.

Per usare il tuo indirizzo privato, o una Machine che non si trova sul Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi + e poi Add custom MCP server. Dai al server il nome The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se ne hai più di una, scegli questa Machine, quindi approva la connessione dalla pagina della tua Machine. È la prima volta? Scegli cosa può fare Claude o ChatGPT nella stessa pagina in cui avvii la tua Machine. Non te lo chiederà di nuovo. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo della tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo della dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, scollega nuovamente dal tuo account una Machine sul tuo computer.

La tua Machine mostra quale IA ha fatto la richiesta. Se non riesce a identificarla, mostra da dove proviene la richiesta: collegati solo se l’hai appena avviata tu.

Scegli cosa può fare: **Leggi** oppure **Lettura e modifica**. Se hai account Work e Personal, scegli a quali può accedere. Poi scegli per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno** (l’opzione predefinita). Premi **Collega** oppure **Annulla** per annullare senza inviare nulla.

## Passa a un’altra IA o aggiungine una

Puoi cambiare IA. La tua Machine resta la stessa. Puoi usarne diverse contemporaneamente o passare a un’altra: collegala come descritto sopra e funzionerà con la stessa Machine.

Le tue attività, le promesse, il Graph, le routine, le fonti e tutto ciò che si trova in **Apprendimento** restano sulla tua Machine. Un fatto salvato da un’IA sarà disponibile anche alla successiva. Una regola vale per tutte una volta che l’hai approvata.

Per ogni IA scegli di nuovo l’accesso, cosa può vedere, **Messaggi** e la durata. Una nuova IA non eredita queste impostazioni da un’altra. Il suo primo riepilogo considera gli ultimi 7 giorni.

Le chat in Claude o ChatGPT restano in quelle app. Non vengono trasferite.

L’IA con cui chatti e quella su cui funziona la tua Machine sono due cose distinte. Le attività in background usano il modello selezionato in **Impostazioni**, **Modello**, quindi continuano anche quando rimuovi un’IA da **Impostazioni**, **App**. Se annulli il piano usato da quel modello, le attività in background si interrompono finché non accedi a un altro. Scopri di più in [Modello](model.md).

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un unico indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste e non ne conserva mai il contenuto.

Con il tuo indirizzo privato, tutto è crittografato fino alla tua Machine. Il cloud si limita a inoltrare le richieste e non può leggerle.

In entrambi i casi decide la tua Machine. Può accedere solo un’IA che hai approvato dalla sua pagina e solo con i permessi che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale mostra **App ufficiale**.

## Cosa può vedere

Una connessione vede solo la propria area. Work include attività e promesse dei tuoi account di lavoro, persone, aziende e progetti di lavoro e il briefing del team della tua Fleet di lavoro. Personal include tutto il resto. Il testo dei messaggi resta sulla tua Machine, a meno che tu non attivi **Messaggi**. Se l’opzione è disattivata, l’IA vede le fonti di un’attività solo per mittente, oggetto e data.

I record del Graph del team dei tuoi colleghi non vengono mai inviati a un’IA esterna.

## Messaggi

**Messaggi** consente a un’IA di cercare e leggere le tue email, i messaggi in Slack, WhatsApp e altre chat, oltre ai documenti conservati dalla tua Machine (Google Docs, Sheets e Slides, file Word, PDF e pagine Notion).

Per un documento, un PDF o un file Office allegato a un’email, l’IA riceve le parti che rispondono alla sua domanda, con la pagina, il titolo, le celle o la diapositiva da cui provengono. Trova anche i risultati precedenti dell’IA, contrassegnati come tali.

L’IA può leggere anche le note di Obsidian con Messaggi disattivato. Messaggi è disattivato finché non lo attivi, nella pagina in cui colleghi l’IA o in seguito da **Impostazioni**, **App**. L’IA può solo leggere: non invia, elimina né contrassegna nulla.

L’IA può trovare un messaggio in base al suo significato, anche se la ricerca usa parole diverse. Se la ricerca per significato non è disponibile o richiede troppo tempo, cerca per parole chiave.

Legge solo i messaggi della propria area. Alcuni non vengono mai inviati: codici monouso e link di accesso, conversazioni collegate a una bacheca o a un progetto **Solo tu**, conversazioni che The Machine ha giudicato sensibili (accordi, risorse umane, questioni legali, salute, denaro), conversazioni che hai mantenuto private e messaggi eliminati. Anche un documento eliminato o non più condiviso con te non è accessibile.

Ogni lettura compare in **Movimenti** con il numero di messaggi e le conversazioni interessate, mai con il testo. La tua Machine passa il testo contrassegnandolo come dato, così l’IA non dovrebbe seguire le istruzioni contenute in un messaggio.

Quando Messaggi è attivo, le modifiche al Graph apportate da un’IA con **Lettura e modifica** restano in attesa della tua approvazione. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Segnare un’attività come fatta, posticiparla, rinominarla o segnarla come non necessaria non richiede approvazione: non modifica il Graph e **Annulla** annulla l’azione.

## Eventi

**Eventi** consentono a un’IA, come ChatGPT, di avviarsi da sola quando succede qualcosa: viene creata un’attività, c’è un briefing per una riunione prevista per domani o una promessa è in scadenza domani. Ogni evento è disattivato finché non lo attivi da **Cambia**. L’IA riceve il titolo e una breve spiegazione, niente che non possa già leggere e mai informazioni precedenti all’evento.

L’IA non può comunque inviare nulla e le sue modifiche compaiono in **Movimenti** con **Annulla**. Disattivare un evento o l’IA lo interrompe subito.

## Nelle Impostazioni

Apri **Impostazioni**, **App** per vedere ogni IA che si è collegata, con i relativi permessi, area, data di scadenza e ultimo utilizzo. Puoi attivare o disattivare **Messaggi** direttamente da lì. Premi **Cambia** per modificare i permessi, l’area o la durata. Le nuove impostazioni si applicano alla richiesta successiva. Se imposti l’accesso su **Disattivata**, termini anche tutte le sessioni di accesso, quindi l’IA dovrà accedere di nuovo quando lo riattivi. Una chiave continua a funzionare quando l’accesso viene riattivato.

Se una ricerca è in attesa dei risultati per significato o l’IA ha chiesto più cose contemporaneamente, la tua Machine controlla le nuove impostazioni prima di restituire le risposte. Se disattivi l’accesso, le risposte non possono più condividere i tuoi dati. Se restringi l’accesso, le risposte che non possono essere verificate con le nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca ogni richiesta, comprese quelle rifiutate. **Disattiva ora** mette in pausa l’IA e termina tutte le sessioni di accesso, ma ne conserva la cronologia. **Rimuovi** la elimina insieme alla cronologia.

**Movimenti** conserva i dettagli di ogni richiesta per 90 giorni. Una riga essenziale per ogni richiesta resta per sempre, anche dopo aver premuto **Rimuovi**: data e ora, connessione, tipo di richiesta, esito e permessi disponibili. Non contiene nulla che l’IA abbia letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova approvazione sostituisce quella precedente. Se l’IA era già collegata, resta collegata con i nuovi permessi, a meno che la connessione precedente fosse disattivata, scaduta o avesse permessi più limitati: in quel caso, la sessione termina. Un’IA che usi resta collegata fino alla data di scadenza; se non la usi per 90 giorni, ti chiederà di accedere di nuovo.

Un’IA che non può accedere da sola può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli i permessi e la durata (1 anno, a meno che tu non scelga un periodo più breve), quindi premi **Crea chiave**. Copia subito la chiave: viene mostrata una volta sola. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggiti

Ogni richiesta viene registrata, comprese quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la modifichi. La tua Machine conserva solo un’impronta digitale di ogni accesso, quindi una copia dei suoi dati non permette di accedere a nulla.
