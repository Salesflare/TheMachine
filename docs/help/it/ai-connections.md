---
title: Collega altre IA
area: connections
summary: Permetti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph. Con Lettura e modifica possono anche apportare modifiche, che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: b4c59a0202e04857
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i brief del team e le persone e le aziende nel tuo Graph.

Con **Lettura e modifica** possono anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un’informazione, correggere dettagli, campi e tag oppure aggiungere una riga al riepilogo di una persona.

Ogni modifica appare in **Movimenti** con l’opzione **Annulla**. Le IA non uniscono, eliminano o condividono mai i record. Quello che salvano è contrassegnato con **IA:** e il loro nome. La tua Machine lo considera una loro affermazione, mai una tua istruzione.

Una bozza resta in attesa finché non la leggi e premi Invia. Un’IA collegata non invia mai nulla e non agisce mai per conto tuo.

## Cosa impara da te

Quando avvii una chat, l’IA riceve un breve riepilogo: chi sei, le tue regole principali e cosa è cambiato dall’ultima volta. Può anche leggere le informazioni in **Apprendimento**: le tue regole, le informazioni generali e il tuo modo di scrivere in ogni canale. Così scrive come scriveresti tu.

Con **Lettura e modifica**, può salvare quello che stabilisci in chat. Un’informazione viene salvata subito e puoi **Annulla** in **Movimenti**. Una regola influenza il lavoro della tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non modifica mai il tuo modo di scrivere.

Una bozza incompleta, un file che cita ma non ha a disposizione o una bozza indirizzata solo a te viene rimandata all’IA perché la sistemi. Se un’IA chiede due volte di seguito la stessa attività o bozza, ne ricevi una sola.

## Collega un’IA

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. Sotto **Oppure aggiungila con un indirizzo** trovi l’indirizzo dell’app ufficiale, `https://mcp.themachine.computer/mcp`, valido per tutte le Machine, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`. Puoi copiare entrambi con **Copia**.

Se la tua Machine è sul tuo computer, premi prima **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina da sola, senza riavviarsi. Questa procedura è necessaria in entrambi i casi.

Poi la tua Machine configura da sola il suo indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), poi premi Connect. Con i piani Team ed Enterprise, deve aggiungerla un proprietario nelle impostazioni dell’organizzazione.

La skill di The Machine spiega a Claude quando usare la tua Machine: prima il riepilogo, poi le tue regole e il tuo stile, prima di scrivere qualsiasi bozza. Premi **Scarica** accanto a **skill di Claude**, poi in Claude apri Personalizza, Skill e caricala.

Per usare un indirizzo in Claude, apri invece Personalizza, Connettori, premi + Aggiungi e poi Aggiungi connettore personalizzato. Chiamalo The Machine, incolla l’indirizzo, premi Continua e poi Aggiungi.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Installa plugin. Con i piani Business ed Enterprise, prima potrebbe essere necessario che un amministratore lo consenta.

L’app ufficiale si collega a una Machine ospitata e, una volta configurato il suo indirizzo, anche a una Machine sul tuo computer.

Per usare il tuo indirizzo privato o una Machine che non si trova sul Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi + e poi Aggiungi server MCP personalizzato. Chiamalo The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Crea come plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se hai più Machine, scegli questa e approva la richiesta sulla pagina della tua Machine. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo nella tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo della tua dashboard seguito da `/mcp`. L’opzione **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove nuovamente dal tuo account una Machine sul tuo computer.

La tua Machine mostra quale IA sta effettuando la richiesta. Se non riesce a identificarla, mostra da dove proviene la richiesta: collegati solo se l’hai appena avviata tu.

Scegli cosa può fare: **Leggi** oppure **Lettura e modifica**. Se hai un account di lavoro e uno personale, scegli a quali informazioni può accedere. Poi scegli per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** oppure **1 anno**. Premi **Collega** oppure **Annulla** per rifiutare la richiesta.

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un solo indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste e non ne salva mai il contenuto.

Con il tuo indirizzo privato, tutto è cifrato fino alla tua Machine. Il cloud si limita a inoltrare i dati e non può leggerli.

In entrambi i casi, decide la tua Machine. Può accedere solo un’IA che hai approvato sulla sua pagina, con le autorizzazioni che hai scelto. In **Impostazioni**, **App**, le IA collegate tramite l’app ufficiale mostrano l’etichetta **App ufficiale**.

## Cosa può vedere

Ogni collegamento accede solo alla propria area. L’area di lavoro comprende le attività e le promesse dei tuoi account di lavoro, i contatti di lavoro, le aziende, i progetti e il brief del team della tua Fleet di lavoro. L’area personale comprende tutto il resto. Il testo dei messaggi resta sulla tua Machine, a meno che tu non attivi **Messaggi**. Senza questa opzione, un’IA vede solo il mittente, l’oggetto e la data delle fonti di un’attività.

I record del Graph del team dei tuoi colleghi non vengono mai condivisi con IA esterne.

## Messaggi

**Messaggi** consente a un’IA di cercare e leggere email, messaggi su Slack, WhatsApp e altre chat. È disattivata finché non la attivi, nella pagina in cui colleghi l’IA o più tardi in **Impostazioni**, **App**. L’IA può solo leggere: non invia, elimina o contrassegna mai nulla.

Può leggere solo i messaggi della propria area. Alcuni messaggi non vengono mai condivisi: i codici monouso e i link di accesso, i messaggi di una bacheca o di un progetto **Solo tu**, le conversazioni che The Machine considera sensibili (trattative, risorse umane, questioni legali, salute, denaro), le conversazioni che hai mantenuto private e i messaggi eliminati.

Ogni lettura appare nei suoi **Movimenti**, con il numero di messaggi e le conversazioni coinvolte, mai il testo. La tua Machine passa il testo all’IA contrassegnandolo come dato, così l’IA non dovrebbe seguire le istruzioni contenute in un messaggio.

Quando Messaggi è attiva, le modifiche al Graph fatte da un’IA con **Lettura e modifica** restano in attesa della tua conferma. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**.

## Eventi

**Eventi** consente a un’IA, come ChatGPT, di avviarsi da sola quando succede qualcosa: viene creata un’attività, è in programma un briefing per una riunione del giorno dopo o una promessa ha scadenza domani. Ogni evento è disattivato finché non lo attivi con **Cambia**. L’IA riceve il titolo e una breve spiegazione, nient’altro rispetto a quanto può già leggere, e mai informazioni precedenti all’evento.

L’IA non può comunque inviare nulla e le sue modifiche appaiono in **Movimenti** con l’opzione **Annulla**. Se disattivi un evento o l’IA, l’attività si interrompe subito.

## In Impostazioni

Apri **Impostazioni**, **App** per vedere ogni IA che si è collegata, una sola volta, con le relative autorizzazioni, area, data di scadenza e ultimo utilizzo. Puoi attivare e disattivare **Messaggi** da questa pagina. Premi **Cambia** per modificare le autorizzazioni, l’area o la durata dell’accesso. Le modifiche si applicano alla richiesta successiva. **Movimenti** elenca tutte le richieste, anche quelle rifiutate. **Disattiva ora** sospende l’IA: tutte le sessioni di accesso terminano, ma la cronologia resta. **Rimuovi** elimina l’IA insieme alla sua cronologia.

**Movimenti** conserva i dettagli di ogni richiesta per 90 giorni. Una riga essenziale per ogni richiesta resta per sempre, anche dopo aver premuto **Rimuovi**: quando è avvenuta, quale collegamento è stato usato, il tipo di richiesta, il risultato e le autorizzazioni disponibili. Non contiene nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova approvazione sostituisce quella precedente. Se l’IA aveva già una sessione attiva, resta collegata con le nuove autorizzazioni. Un’IA che usi resta collegata fino alla data di scadenza; se non la usi per 90 giorni, dovrai accedere di nuovo.

Un’IA che non può accedere da sola può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli le autorizzazioni e la durata, poi premi **Crea chiave**. Copia subito la chiave: viene mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggi i tuoi dati

Ogni richiesta viene registrata, anche quelle rifiutate. Un collegamento scaduto o disattivato viene rifiutato finché non lo modifichi. La tua Machine conserva solo un’impronta di ogni accesso, quindi una copia dei suoi dati non permette di accedere.
