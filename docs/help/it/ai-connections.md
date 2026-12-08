---
title: Collegare altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph. Con Lettura e modifica possono anche aggiungere attività, segnarle come fatte e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 4b66213f942bb116
---
## Cosa può fare un'altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono connettersi alla tua Machine. Possono leggere le tue attività, le promesse, i briefing del team e le persone e le aziende nel tuo Graph.

Vedono ogni attività nella stessa sezione in cui si trova nell'elenco **Attività**, con lo stesso stato: quelle che risultano fatte sono insieme a quelle fatte, non a quelle aperte.

Con **Lettura e modifica** possono anche aggiungere un'attività o una bozza di email e aggiornare il tuo Graph: salvare un'informazione, correggere dettagli, campi e tag oppure aggiungere una riga al riepilogo di una persona.

Possono anche segnare come fatta un'attività aperta se glielo chiedi, per esempio «segna come fatta quella del contratto». Funziona come **Segna come fatto** nell'app: anche una pagina attività condivisa e la tua Fleet la vedono come fatta, proprio come quando la segni tu. L'attività indica quale IA l'ha segnata, così sai che non sei stato tu. Non possono segnare un'attività come fatta mentre la tua Machine ci sta lavorando o se è programmata per essere inviata, e possono farlo al massimo 20 volte al giorno.

Ogni modifica appare in **Movimenti** con l'opzione **Annulla**. Se annulli un'attività segnata come fatta, torna aperta, come succede con **Annulla** nell'app. Come nell'app, non puoi annullare ciò che una pagina attività condivisa o la tua Fleet hanno già visto. Non uniscono, eliminano né condividono mai record. Ciò che salvano è contrassegnato con **IA:** e il loro nome, e la tua Machine lo considera una loro affermazione, mai un'istruzione per te.

Una bozza resta in attesa finché non la leggi e premi Invia tu. Un'IA connessa non invia mai messaggi e non svolge mai un'attività al posto tuo.

## Cosa impara da te

Quando avvii una chat, l'IA riceve un breve briefing: chi sei, le tue regole principali, le promesse in scadenza e cosa è cambiato dall'ultima volta. Quando sa cosa hai chiesto, può ricevere un briefing solo su quell'argomento. Può anche leggere ciò che trova in **Apprendimento**: le tue regole, le informazioni generali e il tuo modo di scrivere in ogni canale. Così scrive come faresti tu.

Con **Lettura e modifica**, può salvare ciò che stabilisci nella chat. Un'informazione viene salvata subito e puoi annullarla in **Movimenti**. Una regola guida il lavoro della tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non modifica mai il tuo modo di scrivere.

Può anche chiedere come è nata un'attività: perché è stata creata, come è cambiata e come si è conclusa. Se attivi **Messaggi**, può chiedere perché da un messaggio non è nata un'attività. Ciò che hai mantenuto privato resta escluso.

Una bozza con parti da compilare, un file che cita ma che non ha o solo il tuo indirizzo viene rimandata all'IA perché la corregga. Se un'IA chiede due volte di seguito la stessa attività o bozza, ne ricevi una sola.

## Connetti un'IA

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. Sotto **Oppure aggiungila con un indirizzo** trovi l'indirizzo unico dell'app ufficiale per ogni Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con l'opzione **Copia**.

Su una Machine installata sul tuo computer, premi prima **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: verifica che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina da sola, senza riavviarsi. Serve per entrambe le modalità.

Poi la tua Machine configura da sola il suo indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), poi premi Connect. Con i piani Team ed Enterprise, un proprietario deve aggiungerla nelle impostazioni dell'organizzazione.

La skill di The Machine indica a Claude quando usare la tua Machine: prima il briefing, poi le tue regole e il tuo stile, prima di scrivere. Premi **Scarica** accanto a **skill di Claude**, poi in Claude apri Personalizza, Skill e caricala.

Per usare un indirizzo in Claude, invece, apri Personalizza, Connettori, premi + Aggiungi, poi Aggiungi connettore personalizzato. Chiamalo The Machine, incolla l'indirizzo, premi Continua e poi Aggiungi.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Installa plugin. Con i piani Business ed Enterprise, un amministratore potrebbe doverlo autorizzare prima.

L'app ufficiale si collega a una Machine ospitata e a una Machine sul tuo computer, una volta che ha un indirizzo.

Per il tuo indirizzo privato, o per una Machine che non è sulla Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi +, poi Aggiungi server MCP personalizzato. Chiamalo The Machine, incolla l'indirizzo e scegli OAuth. Conferma l'avviso e premi Crea come plugin. Il tuo piano o spazio di lavoro deve consentire l'uso di server MCP personalizzati.

Con l'app ufficiale, l'IA ti chiede di accedere con il tuo account The Machine. Se hai più di una Machine, scegli quella giusta, poi approva la richiesta dalla pagina della tua Machine. Con l'indirizzo privato, l'IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo nella tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l'indirizzo della tua dashboard seguito da `/mcp`. L'opzione **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove dal tuo account una Machine installata sul tuo computer.

La tua Machine mostra quale IA sta facendo la richiesta. Se non riesce a identificarla, mostra da dove proviene la richiesta: connettiti solo se l'hai appena avviata tu.

Scegli cosa può fare: **Leggi** oppure **Lettura e modifica**. Se hai account di lavoro e personali, scegli cosa può vedere. Poi scegli per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno**. Premi **Collega** oppure **Annulla** per rifiutare la richiesta.

## App ufficiale o indirizzo privato

L'app ufficiale è la soluzione più semplice: un solo indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste e non ne salva mai il contenuto.

Con il tuo indirizzo privato, tutto è crittografato fino alla tua Machine. Il cloud si limita a inoltrare le richieste e non può leggerle.

In entrambi i casi decide la tua Machine. Può accedere solo un'IA che hai approvato dalla sua pagina, con le autorizzazioni che hai scelto. In **Impostazioni**, **App**, un'IA collegata tramite l'app ufficiale mostra **App ufficiale**.

## Cosa può vedere

Una connessione vede solo la sua area. L'area di lavoro comprende le attività e le promesse dei tuoi account di lavoro, le persone, le aziende e i progetti di lavoro e il briefing del team della tua Fleet di lavoro. L'area personale comprende tutto il resto. Il testo dei messaggi resta sulla tua Machine, a meno che tu non attivi **Messaggi**: senza questa opzione, un'IA vede solo il mittente, l'oggetto e la data delle fonti di un'attività.

I record del Graph del team dei tuoi colleghi non vengono mai condivisi con un'IA esterna.

## Messaggi

**Messaggi** consente a un'IA di cercare e leggere le tue email, i messaggi Slack, WhatsApp e le altre chat. È disattivata finché non la attivi, dalla pagina in cui connetti l'IA o più tardi in **Impostazioni**, **App**. L'IA può solo leggere: non invia, elimina o contrassegna mai nulla.

Legge solo i messaggi della sua area. Alcuni non vengono mai condivisi: codici monouso e link di accesso, messaggi di una bacheca o di un progetto **Solo tu**, thread che The Machine ha ritenuto sensibili (accordi, risorse umane, questioni legali, salute, denaro), thread che hai mantenuto privati e messaggi eliminati.

Ogni lettura appare nei suoi **Movimenti** con il numero di messaggi e i thread coinvolti, mai con il testo. La tua Machine passa il testo all'IA contrassegnandolo come dato, così l'IA non dovrebbe seguire le istruzioni contenute in un messaggio.

Quando Messaggi è attivo, le modifiche al Graph apportate da un'IA con **Lettura e modifica** restano in attesa della tua conferma. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Segnare un'attività come fatta non richiede conferma: non modifica nulla nel tuo Graph e **Annulla** la riapre.

## Eventi

**Eventi** consente a un'IA, come ChatGPT, di avviarsi da sola quando succede qualcosa: viene creata un'attività, c'è un briefing per una riunione prevista per domani oppure una promessa scade domani. Ogni evento è disattivato finché non lo attivi in **Cambia**. A quel punto l'IA riceve il titolo e una breve spiegazione, niente che non potesse già leggere e mai informazioni precedenti all'evento.

L'IA non può comunque inviare nulla e le sue modifiche appaiono in **Movimenti** con l'opzione **Annulla**. Se disattivi un evento o l'IA, l'esecuzione si interrompe subito.

## Nelle Impostazioni

Apri **Impostazioni**, **App** per vedere tutte le IA che si sono connesse, una sola volta per IA, con le relative autorizzazioni, area, data di scadenza e ultimo utilizzo. Puoi attivare e disattivare **Messaggi** direttamente da qui. Premi **Cambia** per modificare le autorizzazioni, l'area o la durata. La modifica viene applicata alla richiesta successiva. Impostando le autorizzazioni su **Disattivata** termini anche tutte le sessioni di accesso, quindi l'IA dovrà accedere di nuovo quando le riattivi. Una chiave continua a funzionare quando l'accesso viene riattivato.

**Movimenti** elenca tutte le richieste, anche quelle rifiutate. **Disattiva ora** mette in pausa l'IA: tutte le sessioni di accesso terminano, ma la cronologia resta. **Rimuovi** la elimina insieme alla cronologia.

**Movimenti** conserva i dettagli di ogni richiesta per 90 giorni. Una riga essenziale per ogni richiesta resta per sempre, anche dopo **Rimuovi**: indica quando è avvenuta, quale connessione è stata usata, il tipo di richiesta, il risultato e le autorizzazioni disponibili. Non contiene nulla di ciò che l'IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova approvazione sostituisce quella precedente. Se avevi già effettuato l'accesso a quell'IA, resta connessa con le nuove autorizzazioni, a meno che quelle precedenti fossero disattivate, scadute o più limitate: in quel caso la sessione termina. Un'IA che usi resta connessa fino alla data di scadenza; se non la usi per 90 giorni, ti chiederà di accedere di nuovo.

Un'IA che non può accedere da sola può usare una chiave. Sotto **Aggiungi una chiave**, assegnale un nome, scegli le autorizzazioni e la durata, poi premi **Crea chiave**. Copia subito la chiave: viene mostrata una sola volta. L'IA la invia come `Authorization: Bearer <key>`.

## Proteggi il tuo account

Ogni richiesta viene registrata, anche quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la modifichi. La tua Machine conserva solo un'impronta digitale di ogni accesso, quindi una copia dei suoi dati non permette di accedere.
