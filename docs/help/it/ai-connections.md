---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph. Con Lettura e modifica possono aggiungere attività, posticiparle, segnarle come completate e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: c54400d736559e41
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i brief del team, le skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono anche mostrarle come comandi slash. Tutti i messaggi letti durante la preparazione, compresi quelli correlati, devono rientrare nell’accesso Lavoro o Personale della connessione.

Le skill restano sulla tua Machine se provengono da note o se le loro fonti sono private, mancanti o non registrate. Una risposta è privata se la relativa conversazione è collegata a un progetto **Solo tu**.

L’IA vede ogni attività nell’elenco **Attività** in cui si trova, con lo stesso stato: quelle che sembrano completate sono insieme a quelle completate, non a quelle aperte.

Con **Lettura e modifica** può anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, correggere dettagli, campi e tag oppure aggiungere una riga al riepilogo di una persona.

Può anche segnare come completata un’attività aperta se glielo chiedi, per esempio: «segna come completata quella del contratto». Funziona come **Segna come completata** nell’app: anche una pagina attività condivisa e la tua Fleet la vedranno completata, come quando la completi tu. L’attività indica quale IA l’ha completata, così sai che non sei stato tu. L’IA non può completarla mentre la tua Machine ci sta lavorando o se ha un invio programmato. Può completarne al massimo 20 al giorno.

Lo stesso vale per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra Lavoro e Personale, se glielo chiedi, per esempio: «posticipa quella della fattura a lunedì». Ogni operazione funziona come il relativo pulsante nell’app, con un limite di 20 al giorno per ciascuna. Le operazioni Non serve, Rinomina e Sposta vengono indicate come modifiche, così la tua app IA può chiederti di confermarle.

Può anche segnare una promessa come completata o non necessaria, spostarne la data, mettere in pausa o riprendere una routine e correggere la descrizione di un progetto. Ogni operazione funziona come il relativo pulsante in The Machine, con un limite di 20 al giorno per ciascuna. Per le routine serve una connessione con accesso sia a Lavoro sia a Personale. Le routine nuove o modificate restano in The Machine.

Ogni modifica appare in **Movimenti** con **Annulla**. Annullando un’attività segnata come completata, la riapri, proprio come con **Annulla** nell’app. Annullando un posticipo, l’attività torna com’era; annullando una rinomina, viene ripristinato il titolo precedente; annullando uno spostamento, l’attività torna dov’era. Annullando una promessa, la riapri. Per Non serve, puoi annullare l’operazione entro 5 minuti, come nell’app.

Come nell’app, Annulla non può ritirare ciò che una pagina attività condivisa o la tua Fleet hanno già visto. L’IA non unisce, elimina né condivide mai record. Ciò che salva è contrassegnato con **IA:** e il suo nome; la tua Machine lo considera un’affermazione dell’IA, mai una tua istruzione.

Una bozza resta in attesa finché non la leggi e premi tu stesso Invia. Un’IA collegata non invia mai messaggi e non svolge mai un’attività al posto tuo.

## Cosa impara da te

Quando avvii una chat, l’IA riceve un breve riepilogo: chi sei, le regole principali, le promesse in scadenza e le novità dall’ultima volta. Una volta capito cosa hai chiesto, può ricevere un riepilogo solo su quell’argomento. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere come scrivi in ciascun canale.

L’IA può cercare regole e fatti in base al significato o alle parole esatte, anche termini brevi e anni.

Con **Lettura e modifica**, può salvare ciò che stabilisci in chat. Un fatto viene salvato subito, con **Annulla** in **Movimenti**. Una regola guida il lavoro della tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non cambia mai il tuo modo di scrivere.

Può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e che cosa ne è stato. Se attivi **Messaggi**, può chiedere perché da un messaggio non è nata un’attività. Ciò che hai mantenuto privato resta escluso.

Una bozza con un campo da compilare, un file menzionato ma non disponibile o solo il tuo indirizzo nel campo del destinatario viene rimandata all’IA perché la corregga. Se un’IA chiede due volte di seguito la stessa attività o bozza, ne ricevi una sola.

## Collega un’IA

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. In **Oppure aggiungila con un indirizzo** trovi l’indirizzo ufficiale dell’app, valido per ogni Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con **Copia**.

Su una Machine installata sul tuo computer, prima premi **Configura** sotto **Richiedi il tuo indirizzo**. Si aprirà una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina da sola, senza riavviarsi. Serve in entrambi i casi.

Se l’account supporta la versione 2 del protocollo di abbinamento, invia alla tua Machine le credenziali di abbinamento usando uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768). L’abbinamento funziona anche con gli account che usano la versione 1.

La tua Machine configura poi da sola il suo indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), poi premi Connect. Con i piani Team ed Enterprise, un proprietario deve aggiungerla nelle impostazioni dell’organizzazione.

La skill di The Machine indica a Claude quando usare la tua Machine: prima il riepilogo, poi le tue regole e il tuo stile, prima di scrivere qualsiasi cosa. Premi **Scarica** accanto a **skill di Claude**, poi in Claude apri Customize, Skills e caricala.

Per usare un indirizzo in Claude, invece, apri Customize, Connectors, premi + Add e poi Add custom connector. Chiamalo The Machine, incolla l’indirizzo, premi Continue e poi Add.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Install plugin. Con i piani Business ed Enterprise, potrebbe essere necessario che un amministratore lo autorizzi prima.

L’app ufficiale raggiunge una Machine ospitata e anche una Machine installata sul tuo computer, una volta che ha un indirizzo.

Per usare il tuo indirizzo privato o una Machine che non è su Network, aggiungi un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi + e poi Add custom MCP server. Chiamalo The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account di The Machine. Se hai più di una Machine, scegli quale usare, poi approva la connessione dalla pagina della tua Machine. Con l’indirizzo privato, l’IA raggiunge direttamente la tua Machine.

Anche le IA su un dispositivo della tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo della tua dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove dal tuo account una Machine installata sul tuo computer.

La tua Machine mostra quale IA sta inviando la richiesta. Se non riesce a identificarla, mostra da dove proviene la richiesta: collegati solo se hai appena avviato tu la procedura.

Scegli cosa può fare: **Leggi** o **Lettura e modifica**. Se hai account sia Lavoro sia Personale, scegli a quali può accedere. Poi scegli la durata: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno**. Premi **Collega** oppure **Annulla** per rifiutare la richiesta.

## App ufficiale o indirizzo privato

L’app ufficiale è il modo più semplice: un solo indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste e non ne salva mai il contenuto.

Con il tuo indirizzo privato, tutto è crittografato fino alla tua Machine. Il cloud si limita a inoltrare le richieste e non può leggerle.

In entrambi i casi, decide la tua Machine. Può accedere solo un’IA che hai approvato dalla sua pagina, con i permessi che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale mostra **App ufficiale**.

## Cosa può vedere

Una connessione vede solo la propria area. Lavoro include le attività e le promesse dei tuoi account di lavoro, i contatti di lavoro, le aziende, i progetti e il brief del team della tua Fleet di lavoro. Personale include tutto il resto. Il testo dei messaggi resta sulla tua Machine finché non attivi **Messaggi**: senza questa opzione, un’IA vede solo il mittente, l’oggetto e la data delle fonti di un’attività.

I record del Graph del team dei tuoi colleghi non vengono mai condivisi con un’IA esterna.

## Messaggi

**Messaggi** consente a un’IA di cercare e leggere email, Slack, WhatsApp e altre chat, oltre ai documenti conservati dalla tua Machine (Google Docs, Sheets e Slides, file Word, PDF e pagine Notion).

Per un documento, l’IA riceve le parti che rispondono alla sua domanda, con l’indicazione della pagina, del titolo o delle celle da cui provengono. Può leggere le tue note di Obsidian anche se Messaggi è disattivato. L’opzione resta disattivata finché non la attivi, nella pagina in cui colleghi l’IA o in seguito in **Impostazioni**, **App**. L’IA può solo leggere: non invia, elimina né modifica nulla.

L’IA può trovare un messaggio in base al significato, anche se la ricerca usa parole diverse. Se la ricerca per significato non è disponibile o richiede troppo tempo, cerca per parole chiave.

Legge solo i messaggi della propria area. Alcuni non vengono mai condivisi: codici monouso e link di accesso, conversazioni collegate a una bacheca o a un progetto **Solo tu**, conversazioni che The Machine ha identificato come sensibili (affari, risorse umane, questioni legali, salute, denaro), conversazioni che hai mantenuto private e messaggi eliminati. Anche un documento eliminato o non più condiviso con te non è accessibile.

Ogni lettura appare nei **Movimenti** dell’IA, con il numero di messaggi e le conversazioni consultate, mai il testo. La tua Machine passa il testo all’IA contrassegnandolo come dato, così l’IA non dovrebbe seguire le istruzioni contenute in un messaggio.

Mentre Messaggi è attivo, le modifiche al Graph apportate da un’IA con **Lettura e modifica** restano in attesa della tua approvazione. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Completare un’attività, posticiparla, rinominarla o segnarla come non necessaria non richiede approvazione: non modifica nulla nel tuo Graph e **Annulla** ripristina la modifica.

## Eventi

**Eventi** consente a un’IA come ChatGPT di avviarsi da sola quando succede qualcosa: una nuova attività, il briefing di una riunione per domani o una promessa in scadenza domani. Ogni evento è disattivato finché non lo attivi in **Cambia**. L’IA riceve il titolo e una breve spiegazione, senza informazioni che non potesse già leggere e senza mai ricevere informazioni precedenti all’evento.

L’IA non può comunque inviare nulla e le sue modifiche appaiono in **Movimenti** con **Annulla**. Disattivando un evento o l’IA, l’esecuzione si interrompe subito.

## Nelle Impostazioni

Apri **Impostazioni**, **App** per vedere ogni IA che si è collegata, una sola volta, con i relativi permessi, area, data di scadenza e ultimo utilizzo. Puoi attivare o disattivare **Messaggi** direttamente qui. Premi **Cambia** per modificare i permessi, l’area o la durata. La chiamata successiva userà le nuove impostazioni. Impostando l’accesso su **Disattivata**, termini anche tutte le sessioni di accesso, quindi l’IA dovrà accedere di nuovo quando lo riattivi. Una chiave riprende a funzionare quando l’accesso viene riattivato.

Se è in corso una ricerca per significato o l’IA ha richiesto più cose contemporaneamente, la tua Machine controlla le nuove impostazioni prima di restituire le risposte. Disattivando l’accesso, impedisci che queste risposte condividano i tuoi dati. Se restringi l’accesso, le risposte che non possono essere verificate con le nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca tutte le chiamate, comprese quelle rifiutate. **Disattiva ora** mette in pausa l’IA e termina tutte le sessioni di accesso, ma conserva la cronologia. **Rimuovi** elimina l’IA e la relativa cronologia.

**Movimenti** conserva i dettagli di ogni chiamata per 90 giorni. Una riga essenziale per ogni chiamata resta per sempre, anche dopo **Rimuovi**: quando è avvenuta, quale connessione è stata usata, il tipo di chiamata, l’esito e i permessi disponibili. Non contiene nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova approvazione sostituisce quella precedente. Se l’IA era già collegata, resta collegata con i nuovi permessi, a meno che quelli precedenti fossero disattivati, scaduti o più limitati: in questi casi, la sessione termina. Un’IA che usi resta collegata fino alla data di scadenza; se non la usi per 90 giorni, dovrai accedere di nuovo.

Un’IA che non può accedere da sola può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli i permessi e la durata, poi premi **Crea chiave**. Copia subito la chiave: viene mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggi i tuoi dati

Ogni chiamata viene registrata, comprese quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la riattivi. La tua Machine conserva solo un’impronta digitale di ogni accesso, quindi una copia dei suoi dati non permette di accedere.
