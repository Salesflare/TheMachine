---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph. Con **Lettura e modifica**, potranno anche aggiungere attività, posticiparle o segnarle come completate e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 41653e248bd5f7cc
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i brief del team e le persone e le aziende nel tuo Graph.

Vedono ogni attività nella stessa sezione della tua lista **Attività** e con lo stesso stato: quelle completate sono tra le attività completate, non tra quelle aperte.

Con **Lettura e modifica** possono anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un’informazione, correggere dettagli, campi e tag oppure aggiungere una riga al riepilogo di una persona.

Possono anche segnare come completata un’attività aperta quando glielo chiedi, per esempio «segna come completata quella del contratto». Funziona come **Segna come completata** nell’app: anche una pagina attività condivisa e la tua Fleet la vedranno come completata, proprio come quando la completi tu. L’attività indica quale IA l’ha completata, così sai che non sei stato tu. Non possono completarla mentre la tua Machine ci sta lavorando o se è programmato un invio. Il limite è di 20 al giorno.

Lo stesso vale per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra Lavoro e Personale, se glielo chiedi, per esempio: «posticipa a lunedì quella della fattura». Ognuna di queste azioni funziona come il relativo pulsante nell’app, con un limite di 20 al giorno per ciascuna. **Non serve**, **Rinomina** e **Sposta** risultano come modifiche, così l’app di IA può chiederti di confermarle.

Possono anche segnare una promessa come completata o non necessaria, spostarne la data, sospendere o riprendere una routine e correggere la descrizione di un progetto. Ogni azione funziona come il relativo pulsante in The Machine, con un limite di 20 al giorno per ciascuna. Per le routine serve una connessione che abbia accesso sia a Lavoro sia a Personale. Le routine nuove o modificate restano in The Machine.

Ogni modifica compare in **Movimenti** con l’opzione **Annulla**. Annullando un’attività completata, la riapri, proprio come succede con **Annulla** nell’app. Annullando un posticipo, l’attività torna disponibile; annullando una rinomina, viene ripristinato il titolo precedente; annullando uno spostamento, l’attività torna dov’era. Annullando una promessa completata, la riapri. Per **Non serve**, puoi annullare l’azione entro 5 minuti, come nell’app.

Come nell’app, **Annulla** non annulla ciò che una pagina attività condivisa o la tua Fleet hanno già visto. Le IA non uniscono, eliminano o condividono mai dati. Ciò che salvano è contrassegnato con **IA:** e il loro nome. La tua Machine lo considera un’informazione fornita dall’IA, mai un’istruzione per sé.

Una bozza resta in attesa finché non la leggi e premi tu stesso Invia. Un’IA collegata non invia mai messaggi e non svolge mai un’attività al posto tuo.

## Cosa impara da te

Quando inizia una chat, l’IA riceve un breve riepilogo: chi sei, le tue regole principali, le promesse in scadenza e cosa è cambiato dall’ultima volta. Dopo aver capito cosa le hai chiesto, può ricevere un riepilogo limitato a quell’argomento. Può anche leggere ciò che contiene **Apprendimento**: le tue regole, le informazioni generali e il tuo modo di scrivere in ogni canale. Così scrive come scriveresti tu.

Con **Lettura e modifica**, può salvare ciò che definite in chat. Un’informazione viene salvata subito, con l’opzione **Annulla** in **Movimenti**. Una regola influisce sul lavoro svolto dalla tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non modifica mai il tuo modo di scrivere.

Può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e com’è andata a finire. Se **Messaggi** è attivo, può chiedere perché da un messaggio non è nata un’attività. Ciò che hai mantenuto privato resta escluso.

Una bozza con campi da compilare, un file citato ma non disponibile o solo il tuo indirizzo come destinatario viene rimandata all’IA perché la sistemi. Se un’IA chiede due volte di seguito la stessa attività o bozza, ne ricevi una sola.

## Collega un’IA

Apri **Impostazioni**, poi **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. Sotto **Oppure aggiungila con un indirizzo** trovi l’indirizzo unico dell’app ufficiale per ogni Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con l’opzione **Copia**.

Su una Machine installata sul tuo computer, premi prima **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si collega da sola, senza riavviarsi. Serve per entrambe le modalità.

Se l’account supporta la versione 2 del protocollo di abbinamento, invia alla tua Machine le credenziali di abbinamento usando uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768). L’abbinamento funziona anche con gli account che usano la versione 1.

La tua Machine configura poi da sola il suo indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), poi premi Connect. Con i piani Team ed Enterprise, è il proprietario dell’organizzazione ad aggiungerla nelle impostazioni dell’organizzazione.

La skill di The Machine indica a Claude quando usarla: prima il brief, poi le tue regole e il tuo stile, prima di scrivere qualsiasi bozza. Premi **Scarica** accanto a **skill di Claude**, poi in Claude apri Customize, Skills e carica la skill.

Per usare un indirizzo in Claude, invece, apri Customize, Connectors, premi + Add e poi Add custom connector. Chiamalo The Machine, incolla l’indirizzo, premi Continue e poi Add.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Install plugin. Con i piani Business ed Enterprise, un amministratore potrebbe doverla autorizzare prima.

L’app ufficiale si collega a una Machine ospitata e, dopo che ha un indirizzo, anche a una Machine sul tuo computer.

Per il tuo indirizzo privato, o per una Machine che non si trova sul Network, aggiungi un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi + e poi Add custom MCP server. Chiamalo The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se hai più Machine, scegli questa e poi autorizzala dalla pagina della tua Machine. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Le IA su un dispositivo nella tua rete privata (Tailscale), come Claude Code o Cursor, possono usare anche l’indirizzo della tua dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove dal tuo account una Machine installata sul tuo computer.

La tua Machine ti mostra quale IA sta facendo la richiesta. Se non riesce a identificarla, mostra da dove proviene la richiesta: collegala solo se hai appena avviato tu la procedura.

Scegli cosa può fare: **Leggi** o **Lettura e modifica**. Se hai sia un account Lavoro sia uno Personale, scegli cosa può vedere. Poi scegli per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno**. Premi **Collega** oppure **Annulla** per rifiutare la richiesta.

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un solo indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste senza mai conservarne il contenuto.

Con il tuo indirizzo privato, tutto è crittografato fino alla tua Machine. Il cloud si limita a inoltrare i dati e non può leggerli.

In entrambi i casi, decide la tua Machine. Può accedere solo un’IA che hai approvato dalla sua pagina, con le autorizzazioni che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale mostra l’etichetta **App ufficiale**.

## Cosa può vedere

Una connessione vede solo la propria area. Lavoro include le attività e le promesse dei tuoi account di lavoro, le persone, le aziende e i progetti di lavoro, oltre al brief del team della tua Fleet di lavoro. Personale include tutto il resto. Il testo dei messaggi resta sulla tua Machine, a meno che tu non attivi **Messaggi**: senza questa opzione, un’IA vede solo il mittente, l’oggetto e la data dei messaggi collegati a un’attività.

I dati del Graph del team dei colleghi non vengono mai condivisi con un’IA esterna.

## Messaggi

**Messaggi** consente a un’IA di cercare e leggere le tue email, i messaggi di Slack, WhatsApp e altre chat. È disattivato finché non lo attivi, durante la connessione o in seguito da **Impostazioni**, **App**. L’IA può solo leggere: non invia, elimina o contrassegna nulla.

Legge solo i messaggi della propria area. Alcuni messaggi non vengono mai condivisi: codici monouso e link di accesso, messaggi di una bacheca o di un progetto **Solo tu**, conversazioni che The Machine ha considerato sensibili (affari, risorse umane, questioni legali, Salute, denaro), conversazioni che hai mantenuto private e messaggi eliminati.

Ogni lettura compare in **Movimenti** con il numero di messaggi e le conversazioni interessate, ma senza il testo. La tua Machine passa il testo all’IA contrassegnandolo come dato, così l’IA non dovrebbe seguire le istruzioni contenute in un messaggio.

Quando **Messaggi** è attivo, le modifiche al Graph di un’IA con **Lettura e modifica** restano in attesa della tua conferma. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Le azioni di completare, posticipare, rinominare o contrassegnare un’attività come non necessaria non richiedono conferma: non modificano il tuo Graph e **Annulla** le ripristina.

## Eventi

**Eventi** permette a un’IA come ChatGPT di avviarsi da sola quando succede qualcosa: quando arriva una nuova attività, per preparare il brief di una riunione per il giorno dopo o quando una promessa scade il giorno dopo. Ogni evento è disattivato finché non lo attivi in **Cambia**. L’IA riceve il titolo e una breve spiegazione, e nient’altro che non potesse già leggere. Non riceve mai informazioni precedenti all’evento.

L’IA non può comunque inviare nulla e le sue modifiche compaiono in **Movimenti** con l’opzione **Annulla**. Disattivando un evento o l’IA, l’evento si interrompe subito.

## Nelle impostazioni

Apri **Impostazioni**, poi **App**, per vedere ogni IA collegata, una sola volta, con le relative autorizzazioni, area, data di scadenza e ultimo utilizzo. Puoi attivare o disattivare **Messaggi** da qui. Premi **Cambia** per modificare le autorizzazioni, l’area o la durata. La modifica si applica alla richiesta successiva. L’accesso **Disattivata** termina anche tutte le sessioni, quindi l’IA dovrà accedere di nuovo quando la riattivi. Una chiave continua a funzionare quando viene riattivata.

**Movimenti** elenca tutte le richieste, comprese quelle rifiutate. **Disattiva ora** sospende l’accesso: tutte le sessioni terminano, ma la cronologia resta. **Rimuovi** elimina l’IA e la relativa cronologia.

**Movimenti** conserva i dettagli di ogni richiesta per 90 giorni. Una riga essenziale per ogni richiesta resta per sempre, anche dopo **Rimuovi**: data e ora, connessione, tipo di richiesta, esito e autorizzazioni disponibili. Non contiene nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova autorizzazione sostituisce quella precedente. Se l’IA era già collegata, resta collegata con le nuove autorizzazioni, a meno che quelle precedenti fossero disattivate, scadute o più limitate: in tal caso, la sessione termina. Le IA che usi restano collegate fino alla data di scadenza; se non ne usi una per 90 giorni, dovrai accedere di nuovo.

Un’IA che non può accedere da sola può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli le autorizzazioni e la durata, poi premi **Crea chiave**. Copia subito la chiave: viene mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggi il tuo account

Ogni richiesta viene registrata, anche quelle rifiutate. Le connessioni scadute o disattivate vengono rifiutate finché non le modifichi. La tua Machine conserva solo un’impronta digitale di ogni accesso, quindi una copia dei suoi dati non consente di accedere.
