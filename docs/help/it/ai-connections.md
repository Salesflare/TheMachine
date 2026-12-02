---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph. Con Lettura e modifica possono apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: cf81ddf599c72107
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i brief del team e le persone e le aziende nel tuo Graph.

Vedono ogni attività nella stessa sezione della tua lista **Attività** e con lo stesso stato: quelle che risultano completate sono tra quelle completate, non tra quelle aperte.

Con **Lettura e modifica** possono anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, correggere dettagli, campi e tag o aggiungere una riga al riepilogo di una persona.

Ogni modifica compare in **Movimenti**, con **Annulla**. Non uniscono, eliminano o condividono mai i record. Quello che salvano è contrassegnato con **IA:** e il loro nome. La tua Machine lo considera una loro affermazione, mai un’istruzione per te.

Una bozza resta in attesa finché non la leggi e premi tu stesso Invia. Un’IA collegata non invia mai nulla e non agisce mai per te.

## Cosa impara da te

Quando avvii una chat, l’IA riceve un breve riepilogo: chi sei, le tue regole principali e cosa è cambiato dall’ultima volta. Può anche leggere quello che contiene **Apprendimento**: le tue regole, i fatti generali e il tuo modo di scrivere in ogni canale. Così scrive come scriveresti tu.

Con **Lettura e modifica** può salvare ciò che concordi in chat. Un fatto viene salvato subito e puoi annullarlo in **Movimenti**. Una regola influenza il lavoro della tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non modifica mai il tuo modo di scrivere.

Può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e com’è andata a finire. Se attivi **Messaggi**, può chiedere perché da un messaggio non è nata un’attività. Quello che hai tenuto privato resta escluso.

Se a una bozza manca qualcosa da compilare, se cita un file che non ha o se contiene solo il tuo indirizzo, l’IA la riceve di nuovo per correggerla. Se un’IA chiede due volte di seguito la stessa attività o bozza, ne ricevi una sola.

## Collegane una

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. Sotto **Oppure aggiungila con un indirizzo** trovi l’indirizzo dell’app ufficiale, uguale per ogni Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con **Copia**.

Se la Machine è sul tuo computer, premi prima **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina da sola, senza riavviarsi. Serve in entrambi i casi.

Poi la tua Machine configura da sola il suo indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), poi premi Connect. Con i piani Team ed Enterprise, è necessario che un proprietario la aggiunga nelle impostazioni dell’organizzazione.

La skill di The Machine dice a Claude quando usare la tua Machine: prima il brief, poi le tue regole e il tuo stile, prima che prepari una bozza. Premi **Scarica** accanto a **skill di Claude**, poi in Claude apri Customize, Skills e caricala.

Per usare un indirizzo in Claude, invece, apri Customize, Connectors, premi + Add, poi Add custom connector. Chiamala The Machine, incolla l’indirizzo, premi Continue e poi Add.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Install plugin. Con i piani Business ed Enterprise, potrebbe essere necessario che un amministratore la abiliti prima.

L’app ufficiale si collega a una Machine ospitata e anche a una Machine sul tuo computer, una volta che ha il suo indirizzo.

Per usare il tuo indirizzo privato o una Machine che non è sulla Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi + e poi Add custom MCP server. Chiamalo The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se hai più Machine, scegli questa e approva la richiesta nella pagina della tua Machine. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo nella tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo della tua dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove dal tuo account una Machine che si trova sul tuo computer.

La tua Machine mostra quale IA sta facendo la richiesta. Se non riesce a identificarla, mostra da dove arriva la richiesta: collegala solo se hai appena avviato tu la procedura.

Scegli cosa può fare: **Leggi** o **Lettura e modifica**. Se hai sia un account di lavoro sia uno personale, scegli a quali dati può accedere. Poi scegli per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno**. Premi **Collega** oppure **Annulla** per interrompere la procedura senza collegarla.

## App ufficiale o indirizzo privato

L’app ufficiale è il modo più semplice: un solo indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste, senza mai salvarne il contenuto.

Con il tuo indirizzo privato, tutto è cifrato fino alla tua Machine. Il cloud si limita a inoltrare le richieste e non può leggerle.

In entrambi i casi, decide la tua Machine. Può accedere solo un’IA che hai approvato nella sua pagina e solo con i permessi che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale è contrassegnata come **App ufficiale**.

## Cosa può vedere

Una connessione vede solo i dati della propria area. L’area di lavoro comprende le attività e le promesse dei tuoi account di lavoro, le persone, le aziende e i progetti di lavoro, oltre al brief del team della tua Fleet di lavoro. L’area personale comprende tutto il resto. Il testo dei messaggi resta sulla tua Machine, a meno che tu non attivi **Messaggi**: senza questa opzione, un’IA vede solo il mittente, l’oggetto e la data delle fonti di un’attività.

I record del Graph del team dei colleghi non vengono mai condivisi con IA esterne.

## Messaggi

**Messaggi** consente a un’IA di cercare e leggere le tue email e le chat di Slack, WhatsApp e altri servizi. È disattivata finché non la attivi, nella pagina in cui colleghi l’IA o più tardi in **Impostazioni**, **App**. Consente solo di leggere: non invia, elimina o contrassegna mai nulla.

L’IA legge solo i messaggi della propria area. Alcuni non vengono mai condivisi: i codici monouso e i link di accesso, i messaggi di una bacheca o un progetto **Solo tu**, le conversazioni che The Machine ha identificato come sensibili (accordi, risorse umane, questioni legali, salute, denaro), le conversazioni che hai tenuto private e i messaggi eliminati.

Ogni lettura compare nei **Movimenti** dell’IA con il numero di messaggi e le conversazioni interessate, mai con il loro testo. La tua Machine invia il testo contrassegnandolo come dato, così l’IA non dovrebbe seguire le istruzioni contenute in un messaggio.

Quando **Messaggi** è attiva, le modifiche al Graph fatte da un’IA con **Lettura e modifica** restano in attesa della tua approvazione. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**.

## Eventi

**Eventi** permette a un’IA come ChatGPT di avviarsi da sola quando succede qualcosa: viene creata un’attività, c’è un briefing per una riunione di domani o una promessa scade domani. Ogni evento è disattivato finché non lo attivi da **Cambia**. L’IA riceve il titolo e una breve spiegazione, senza accedere a informazioni che non potrebbe già leggere e senza ricevere nulla di precedente all’evento.

Non può comunque inviare nulla e le sue modifiche compaiono in **Movimenti**, con **Annulla**. Se disattivi un evento o l’IA, l’evento si interrompe subito.

## Nelle impostazioni

Apri **Impostazioni**, **App** per vedere ogni IA collegata, una sola volta, con i relativi permessi, area, data di scadenza e ultimo utilizzo. Puoi attivare o disattivare **Messaggi** direttamente qui. Premi **Cambia** per modificare i permessi, l’area o la durata. Le modifiche valgono dalla richiesta successiva. Impostando i permessi su **Disattivata**, termini anche tutte le sessioni di accesso: quando li riattivi, l’IA dovrà accedere di nuovo. Una chiave continua a funzionare quando riattivi l’accesso.

**Movimenti** elenca tutte le richieste, anche quelle rifiutate. **Disattiva ora** mette in pausa l’IA e termina tutte le sessioni di accesso, ma conserva la cronologia. **Rimuovi** elimina l’IA e la relativa cronologia.

**Movimenti** conserva i dettagli di ogni richiesta per 90 giorni. Una riga essenziale per ogni richiesta resta per sempre, anche dopo aver premuto **Rimuovi**: indica quando è avvenuta, quale connessione è stata usata, il tipo di richiesta, il risultato e i permessi attivi. Non contiene nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova approvazione sostituisce quella precedente. Se l’IA era già collegata, resta collegata con i nuovi permessi, a meno che quelli precedenti non fossero disattivati, scaduti o più limitati. In quel caso, la sessione termina. Un’IA che usi resta collegata fino alla data di scadenza; se non la usi per 90 giorni, dovrai accedere di nuovo.

Un’IA che non può accedere da sola può usare una chiave. Sotto **Aggiungi una chiave**, assegnale un nome, scegli i permessi e la durata, poi premi **Crea chiave**. Copia subito la chiave: viene mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggere l’account

Ogni richiesta viene registrata, anche quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la modifichi. La tua Machine conserva solo un’impronta di ogni accesso, quindi una copia dei suoi dati non permette di accedere.
