---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph. Con **Lettura e modifica**, possono anche aggiungere attività, posticiparle, segnarle come completate e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 625607db0a95d039
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i brief del team e le persone e le aziende nel tuo Graph.

Vedono ogni attività nella sezione in cui si trova nella tua lista **Attività**, con lo stesso stato: quelle che risultano completate sono tra quelle completate, non tra quelle aperte.

Con **Lettura e modifica** possono anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, correggere dettagli, campi e tag oppure aggiungere una riga al riepilogo di una persona.

Se glielo chiedi, possono anche segnare come completata un’attività aperta, per esempio: «segna come completata quella del contratto». Funziona come **Segna come completata** nell’app: anche una pagina attività condivisa e la tua Fleet la vedono come completata, proprio come quando la completi tu. L’attività indica quale IA l’ha segnata, così sai che non sei stata tu. Non possono completare un’attività mentre la tua Machine ci sta lavorando o mentre è previsto un invio programmato. Possono farlo al massimo 20 volte al giorno.

Lo stesso vale per **Posticipa**, **Non serve** e **Rinomina**, se glielo chiedi, per esempio: «posticipa a lunedì quella della fattura». Ognuna funziona come il relativo pulsante nell’app, fino a 20 volte al giorno. Le modifiche apportate con Non serve e Rinomina vengono segnalate, così la tua app IA può chiederti di confermarle prima.

Ogni modifica appare in **Movimenti**, con l’opzione **Annulla**. Annullando il completamento di un’attività, questa torna aperta, proprio come quando usi **Annulla** nell’app. Annullando un posticipo, l’attività torna com’era. Annullando una rinomina, viene ripristinato il titolo precedente. Per Non serve puoi annullare per 5 minuti, come nell’app.

Come nell’app, Annulla non ritira ciò che una pagina attività condivisa o la tua Fleet hanno già visto. Non uniscono, eliminano o condividono mai record. Ciò che salvano è contrassegnato con **IA:** e il loro nome. La tua Machine lo considera un’affermazione dell’IA, mai un’istruzione per sé.

Una bozza resta in attesa finché non la leggi e premi tu Invia. Un’IA collegata non invia mai messaggi e non svolge mai un’attività al posto tuo.

## Cosa impara da te

Quando inizia una chat, l’IA riceve un breve riepilogo: chi sei, le tue regole principali, le promesse in scadenza e cosa è cambiato dall’ultima volta. Quando sa cosa hai chiesto, può ricevere un riepilogo solo su quell’argomento. Può anche leggere ciò che contiene **Apprendimento**: le tue regole, le informazioni generali e il tuo modo di scrivere in ogni canale. Così scrive come faresti tu.

Con **Lettura e modifica**, può salvare ciò che definite in chat. Un’informazione viene salvata subito, con l’opzione **Annulla** in **Movimenti**. Una regola influenza il lavoro della tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non modifica mai il tuo modo di scrivere.

Può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e come si è conclusa. Se attivi **Messaggi**, può chiedere perché da un messaggio non è nata un’attività. Ciò che hai mantenuto privato resta escluso.

Una bozza che ha ancora parti da completare, un file citato ma non disponibile o che contiene solo il tuo indirizzo viene rimandata all’IA perché la corregga. Se un’IA chiede due volte di seguito la stessa attività o bozza, ne ricevi una sola.

## Collega un’IA

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. In **Oppure aggiungila con un indirizzo** trovi l’indirizzo dell’app ufficiale, uguale per tutte le Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con il pulsante **Copia**.

Su una Machine installata sul tuo computer, premi prima **Configura**, sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina da sola, senza riavviarsi. Serve per entrambe le modalità.

Poi la tua Machine configura da sola il suo indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), poi premi Connect. Nei piani Team ed Enterprise, deve aggiungerla una persona proprietaria dalle impostazioni dell’organizzazione.

La skill di The Machine indica a Claude quando usarla: prima il brief, poi le tue regole e il tuo stile, prima di scrivere qualsiasi cosa. Premi **Scarica** accanto a **skill di Claude**. Poi, in Claude, apri Customize, Skills e carica la skill.

Per usare un indirizzo in Claude, apri invece Customize, Connectors, premi + Add e poi Add custom connector. Assegna il nome The Machine, incolla l’indirizzo, premi Continue e poi Add.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Install plugin. Nei piani Business ed Enterprise, potrebbe essere necessario che una persona con privilegi di amministrazione la autorizzi prima.

L’app ufficiale raggiunge una Machine ospitata e una Machine installata sul tuo computer, una volta configurato il suo indirizzo.

Per usare il tuo indirizzo privato o una Machine che non è sulla Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi + e poi Add custom MCP server. Assegna il nome The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account di The Machine. Se hai più Machine, scegli questa e poi autorizzala dalla pagina della tua Machine. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo della tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo della dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove dal tuo account una Machine installata sul tuo computer.

La tua Machine mostra quale IA sta effettuando la richiesta. Se non riesce a identificarla, indica da dove proviene la richiesta: collegati solo se l’hai appena avviata tu.

Scegli cosa può fare: **Leggi** o **Lettura e modifica**. Se hai account di lavoro e personali, scegli cosa può vedere. Poi scegli per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno**. Premi **Collega** oppure **Annulla** per rifiutare la richiesta.

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un solo indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste e non ne conserva mai il contenuto.

Con il tuo indirizzo privato, tutto viene cifrato fino alla tua Machine. Il cloud si limita a inoltrare le richieste e non può leggerle.

In entrambi i casi, decide la tua Machine. Può accedere solo un’IA che hai approvato dalla sua pagina, con i permessi che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale mostra l’etichetta **App ufficiale**.

## Cosa può vedere

Una connessione vede solo il proprio ambito. L’ambito di lavoro comprende le attività e le promesse dei tuoi account di lavoro, le persone, le aziende e i progetti di lavoro, oltre al brief del team della tua Fleet di lavoro. L’ambito personale comprende tutto il resto. Il testo dei messaggi resta sulla tua Machine, a meno che tu non attivi **Messaggi**: senza questa opzione, un’IA vede solo il mittente, l’oggetto e la data delle fonti di un’attività.

I record del Graph del team delle persone con cui lavori non vengono mai condivisi con IA esterne.

## Messaggi

**Messaggi** consente a un’IA di cercare e leggere le tue email e le chat di Slack, WhatsApp e altre app. È disattivata finché non la attivi, dalla pagina in cui colleghi l’IA o più tardi in **Impostazioni**, **App**. L’IA può solo leggere: non invia, elimina o contrassegna mai nulla.

Legge solo i messaggi del proprio ambito. Alcuni messaggi non vengono mai condivisi: codici monouso e link di accesso, messaggi di una bacheca o di un progetto **Solo tu**, conversazioni che The Machine ha giudicato sensibili (trattative, risorse umane, questioni legali, salute, denaro), conversazioni che hai mantenuto private e messaggi eliminati.

Ogni lettura appare in **Movimenti** con il numero di messaggi e le conversazioni coinvolte, mai con il testo. La tua Machine passa il testo all’IA contrassegnandolo come dato, così l’IA non dovrebbe seguire le istruzioni contenute in un messaggio.

Quando Messaggi è attiva, le modifiche al Graph di un’IA con **Lettura e modifica** aspettano la tua conferma. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Segnare un’attività come completata, posticiparla, rinominarla o contrassegnarla come Non serve non richiede conferma: non modifica nulla nel tuo Graph e **Annulla** permette di ripristinare l’attività.

## Eventi

**Eventi** consente a un’IA come ChatGPT di avviarsi da sola quando succede qualcosa: viene creata una nuova attività, è previsto per domani un brief per una riunione oppure scade una promessa. Ogni evento è disattivato finché non lo attivi in **Cambia**. L’IA riceve il titolo e una breve spiegazione, ma niente che non potesse già leggere e mai informazioni precedenti all’attivazione.

L’IA non può comunque inviare nulla e le sue modifiche appaiono in **Movimenti**, con l’opzione **Annulla**. Se disattivi un evento o l’IA, l’evento si interrompe subito.

## In Impostazioni

Apri **Impostazioni**, **App** per vedere tutte le IA che si sono collegate, ciascuna una sola volta, insieme ai relativi permessi, ambito, data di scadenza e ultimo utilizzo. Puoi attivare o disattivare **Messaggi** direttamente da lì. Premi **Cambia** per modificare i permessi, l’ambito o la durata. La modifica verrà applicata alla richiesta successiva. Impostando i permessi su **Disattivata**, termini anche tutte le sessioni di accesso, quindi l’IA dovrà accedere di nuovo quando riattiverai l’accesso. Una chiave continuerà a funzionare quando la riattivi.

**Movimenti** elenca tutte le chiamate, comprese quelle rifiutate. **Disattiva ora** sospende l’IA: tutte le sessioni di accesso terminano, ma la cronologia resta. **Rimuovi** la elimina insieme alla cronologia.

**Movimenti** conserva i dettagli di ogni chiamata per 90 giorni. Una riga essenziale per ogni chiamata resta per sempre, anche dopo aver premuto **Rimuovi**: indica quando è avvenuta, quale connessione è stata usata, il tipo di chiamata, l’esito e i permessi disponibili. Non contiene nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova autorizzazione sostituisce quella precedente. Se l’IA era già connessa, resta collegata con i nuovi permessi, a meno che quelli precedenti fossero disattivati, scaduti o più limitati: in questi casi la sessione termina. Un’IA che usi resta connessa fino alla data di scadenza. Se non la usi per 90 giorni, ti chiede di accedere di nuovo.

Un’IA che non può accedere da sola può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli i permessi e la durata, poi premi **Crea chiave**. Copia subito la chiave: verrà mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggi il tuo account

Ogni chiamata viene registrata, comprese quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la modifichi. La tua Machine conserva solo un’impronta digitale di ogni accesso, quindi una copia dei suoi dati non consente di accedere.
