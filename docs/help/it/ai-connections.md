---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph. Con **Lettura e modifica**, possono anche apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 2914b39c7c6809b0
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i brief del team e le persone e le aziende nel tuo Graph.

Con **Lettura e modifica** possono anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un’informazione, correggere dettagli, campi e tag oppure aggiungere una riga al riepilogo di una persona.

Ogni modifica appare in **Movimenti**, dove puoi scegliere **Annulla**. Le IA non uniscono, eliminano né condividono mai i record. Quello che salvano viene contrassegnato con **IA:** e il loro nome. La tua Machine lo considera una loro affermazione, mai una tua istruzione.

Una bozza resta in attesa finché non la leggi e premi Invia. Un’IA collegata non invia mai nulla e non agisce mai per conto tuo.

## Cosa impara da te

Quando avvii una chat, l’IA riceve un breve riepilogo: chi sei, le tue regole principali e cosa è cambiato dalla sua ultima visita. Può anche leggere le informazioni in **Apprendimento**: le tue regole, le informazioni generali e il tuo modo di scrivere in ogni canale. Così scrive come scriveresti tu.

Con **Lettura e modifica**, può salvare ciò che definite nella chat. Un’informazione viene salvata subito e puoi annullare l’azione in **Movimenti**. Una regola influisce sul lavoro svolto dalla tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non modifica mai il tuo modo di scrivere.

Può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e cosa ne è stato. Se **Messaggi** è attivo, può chiedere perché da un messaggio non è nata un’attività. Quello che hai mantenuto privato resta escluso.

Una bozza con qualcosa da completare, un file citato ma non disponibile o solo il tuo indirizzo viene rimandata all’IA perché la corregga. Se un’IA richiede la stessa attività o bozza due volte di seguito, ne ricevi una sola.

## Collegane una

Apri **Impostazioni**, poi **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. In **Oppure aggiungila con un indirizzo** trovi l’indirizzo ufficiale dell’app, uguale per tutte le Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con **Copia**.

Se la tua Machine è sul tuo computer, prima premi **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si collega da sola, senza riavviarsi. Serve in entrambi i casi.

Poi la tua Machine configura da sola il suo indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), poi premi Connect. Nei piani Team ed Enterprise, deve aggiungerla un proprietario nelle impostazioni dell’organizzazione.

La skill di The Machine spiega a Claude quando usare la tua Machine: prima il riepilogo, poi le tue regole e il tuo stile, prima di scrivere qualsiasi cosa. Premi **Scarica** accanto a **skill di Claude**, poi in Claude apri Customize, Skills e carica il file.

Per usare un indirizzo in Claude, invece, apri Customize, Connectors, premi + Add, poi Add custom connector. Chiamalo The Machine, incolla l’indirizzo, premi Continue e poi Add.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Install plugin. Nei piani Business ed Enterprise, potrebbe essere necessario che un amministratore lo autorizzi prima.

L’app ufficiale si collega a una Machine ospitata e, una volta configurato il suo indirizzo, anche a una Machine sul tuo computer.

Per usare il tuo indirizzo privato o una Machine che non è sul Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi + e poi Add custom MCP server. Chiamalo The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se hai più di una Machine, scegli questa, poi autorizza il collegamento dalla pagina della tua Machine. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo della tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo della tua dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove dal tuo account una Machine che si trova sul tuo computer.

La tua Machine mostra quale IA sta effettuando la richiesta. Se non riesce a identificarla, mostra da dove arriva la richiesta: collegala solo se hai avviato tu l’operazione.

Scegli cosa può fare: **Leggi** o **Lettura e modifica**. Se hai account di lavoro e personali, scegli a quali può accedere. Poi scegli per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno**. Premi **Collega** oppure **Annulla** per rifiutare la richiesta.

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un solo indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste e non ne conserva mai il contenuto.

Con il tuo indirizzo privato, tutto è cifrato fino alla tua Machine. Il cloud si limita a inoltrare le richieste e non può leggerle.

In entrambi i casi, decide la tua Machine. Può accedere solo un’IA che hai autorizzato dalla sua pagina, con i permessi che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale mostra **App ufficiale**.

## Cosa può vedere

Una connessione vede solo i dati del proprio ambito. L’ambito di lavoro include le attività e le promesse degli account di lavoro, le persone, le aziende e i progetti di lavoro, oltre al brief del team della tua Fleet di lavoro. L’ambito personale include tutto il resto. I messaggi restano sulla tua Machine, a meno che tu non attivi **Messaggi**: senza questa opzione, un’IA vede solo il mittente, l’oggetto e la data delle fonti di un’attività.

I record del Graph del team dei tuoi colleghi non vengono mai condivisi con IA esterne.

## Messaggi

**Messaggi** consente a un’IA di cercare e leggere le tue email, i messaggi Slack, WhatsApp e le altre chat. È disattivato finché non lo attivi, dalla pagina in cui colleghi l’IA o più tardi in **Impostazioni**, **App**. L’IA può solo leggere: non invia, elimina né contrassegna mai nulla.

Può leggere solo i messaggi del proprio ambito. Alcuni non vengono mai condivisi: i codici monouso e i link di accesso, i messaggi di una bacheca o di un progetto **Solo tu**, le conversazioni che The Machine ha considerato sensibili (accordi, risorse umane, questioni legali, Salute, denaro), le conversazioni che hai mantenuto private e i messaggi eliminati.

Ogni lettura appare in **Movimenti**, con il numero di messaggi e le conversazioni interessate, ma mai il testo. La tua Machine passa il testo all’IA contrassegnandolo come dato, così l’IA non dovrebbe seguire le istruzioni contenute in un messaggio.

Quando **Messaggi** è attivo, le modifiche al Graph apportate da un’IA con **Lettura e modifica** restano in attesa della tua conferma. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**.

## Eventi

**Eventi** consente a un’IA come ChatGPT di avviarsi da sola quando succede qualcosa: viene creata una nuova attività, arriva il brief di una riunione per il giorno dopo o una promessa è in scadenza il giorno dopo. Ogni evento è disattivato finché non lo attivi in **Cambia**. L’IA riceve il titolo e una breve spiegazione del motivo, niente che non possa già leggere e mai informazioni precedenti all’attivazione.

L’IA non può comunque inviare nulla e le sue modifiche appaiono in **Movimenti**, dove puoi scegliere **Annulla**. Disattivare un evento o l’IA lo interrompe subito.

## Nelle Impostazioni

Apri **Impostazioni**, poi **App**, per vedere ogni IA collegata, una sola volta, con i relativi permessi, ambito, data di scadenza e ultimo utilizzo. Da qui puoi attivare o disattivare **Messaggi**. Premi **Cambia** per modificare i permessi, l’ambito o la durata della connessione. Le modifiche si applicano alla richiesta successiva. In **Movimenti** trovi tutte le richieste, comprese quelle rifiutate. **Disattiva ora** sospende l’accesso: tutte le sessioni vengono chiuse, ma la cronologia resta. **Rimuovi** elimina l’IA e la relativa cronologia.

**Movimenti** conserva i dettagli di ogni richiesta per 90 giorni. Una riga essenziale per ogni richiesta resta per sempre, anche dopo aver premuto **Rimuovi**: quando è avvenuta, quale connessione è stata usata, il tipo di richiesta, l’esito e i permessi disponibili. Non contiene nulla che l’IA abbia letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova autorizzazione sostituisce quella precedente. Se l’IA era già connessa, resta collegata con i nuovi permessi. Un’IA che usi resta collegata fino alla data di scadenza; se non la usi per 90 giorni, ti chiederà di accedere di nuovo.

Un’IA che non può accedere da sola può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli i permessi e la durata, poi premi **Crea chiave**. Copia subito la chiave: viene mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggi la tua Machine

Ogni richiesta viene registrata, comprese quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la modifichi. La tua Machine conserva solo un’impronta di ogni accesso, quindi una copia dei suoi dati non consente di accedere a nulla.
