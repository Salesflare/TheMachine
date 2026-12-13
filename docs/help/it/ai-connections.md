---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph. Con Lettura e modifica possono anche aggiungere attività, posticiparle o segnarle come fatte, e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 955ffd53714e0a73
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i briefing del team, le skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono anche mostrarle come comandi slash. Tutti i messaggi letti durante la preparazione, compresi quelli correlati, devono rientrare nell’accesso Lavoro o Personale della connessione.

Le skill restano sulla tua Machine se provengono da note o se le loro fonti sono private, mancanti o non registrate. Una risposta è privata se la sua conversazione è collegata a un progetto **Solo tu**.

L’IA vede ogni attività nella lista **Attività** in cui si trova, con lo stesso stato: quelle che sembrano fatte sono tra quelle completate, non tra quelle aperte.

Con **Lettura e modifica** può anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, correggere dettagli, campi e tag o aggiungere una riga al riepilogo di una persona.

Può anche segnare come fatta un’attività aperta quando glielo chiedi, per esempio «segna come fatta quella del contratto». Funziona come **Segna come fatto** nell’app: anche una pagina attività condivisa e la tua Fleet la vedono come completata, proprio come quando la segni come fatta tu. L’attività indica quale IA l’ha segnata, così sai che non sei stato tu. Non può segnarla come fatta mentre la tua Machine ci sta lavorando o mentre è previsto un invio, e può farlo al massimo 20 volte al giorno.

Lo stesso vale per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra Lavoro e Personale, quando glielo chiedi: «posticipa quella della fattura a lunedì». Ognuna funziona come il relativo pulsante nell’app, al massimo 20 volte al giorno. Le azioni Non serve, Rinomina e Sposta sono indicate come modifiche, così la tua app IA può chiederti di confermarle.

Può anche segnare una promessa come fatta o come non necessaria, spostarne la data, mettere in pausa o riprendere una routine e correggere la descrizione di un progetto. Ogni azione funziona come il relativo pulsante in The Machine, al massimo 20 volte al giorno. Per le routine serve una connessione che abbia accesso sia a Lavoro sia a Personale. Le routine nuove o modificate restano in The Machine.

Ogni modifica appare in **Movimenti** con **Annulla**. Annullando un’attività segnata come fatta, la riapri, proprio come con **Annulla** nell’app. Annullando un posticipo, l’attività torna com’era; annullando una rinomina, viene ripristinato il titolo precedente; annullando uno spostamento, torna al posto di prima. Annullando una promessa, la riapri. Per Non serve puoi usare Annulla per 5 minuti, come nell’app.

Come nell’app, Annulla non annulla ciò che una pagina attività condivisa o la tua Fleet hanno già visto. Non uniscono, eliminano né condividono mai record. Ciò che salvano è contrassegnato con **IA:** seguito dal loro nome, e la tua Machine lo considera una loro affermazione, mai una tua istruzione.

Una bozza resta in attesa finché non la leggi e premi Invia tu. Un’IA collegata non invia mai messaggi e non svolge mai un’attività al posto tuo.

## Cosa impara da te

Quando avvii una chat, l’IA riceve un breve briefing: chi sei, le tue regole principali, le promesse in scadenza e le novità dall’ultima volta. Una volta capito cosa hai chiesto, può ricevere un briefing limitato a quell’argomento. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere come scrivi in ogni canale.

L’IA può cercare regole e fatti per significato o con le parole esatte, anche termini brevi e anni.

Con **Lettura e modifica**, può salvare ciò che stabilisci nella chat. Un fatto viene aggiunto subito, con **Annulla** in **Movimenti**. Una regola orienta il lavoro della tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non cambia mai il tuo modo di scrivere.

Può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e come è andata a finire. Se attivi **Messaggi**, può chiedere perché da un messaggio non è nata un’attività. Ciò che hai mantenuto privato resta escluso.

Se una bozza ha parti da compilare, menziona un file che non è disponibile o contiene solo il tuo indirizzo, viene rimandata all’IA perché la corregga. Se un’IA richiede due volte di seguito la stessa attività o bozza, ne ricevi una sola.

## Collega un’IA

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. Sotto **Oppure aggiungila con un indirizzo** trovi l’indirizzo ufficiale dell’app, valido per ogni Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con **Copia**.

Su una Machine installata sul tuo computer, premi prima **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina da sola, senza riavviarsi. Serve per entrambi i metodi.

Se l’account supporta la versione 2 del protocollo di abbinamento, invia alla tua Machine le credenziali di abbinamento usando uno scambio di chiavi post-quantistico ibrido (X25519 + ML-KEM-768). L’abbinamento funziona anche con gli account che usano la versione 1.

La tua Machine configura poi da sola il proprio indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), quindi premi Connetti. Con i piani Team ed Enterprise, un proprietario deve aggiungerla nelle impostazioni dell’organizzazione.

La skill di The Machine indica a Claude quando usare la tua Machine: prima il briefing, poi le tue regole e il tuo stile, prima di scrivere qualsiasi bozza. Premi **Scarica** accanto a **skill di Claude**, poi in Claude apri Personalizza, Skill e caricala.

Per usare un indirizzo in Claude, apri invece Personalizza, Connettori, premi + Aggiungi, poi Aggiungi connettore personalizzato. Chiamalo The Machine, incolla l’indirizzo, premi Continua e poi Aggiungi.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), quindi premi Installa plugin. Con i piani Business ed Enterprise, potrebbe essere necessario che un amministratore lo consenta prima.

L’app ufficiale si collega a una Machine ospitata e, una volta ottenuto il suo indirizzo, anche a una Machine installata sul tuo computer.

Per il tuo indirizzo privato, o per una Machine che non si trova sul Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi + e poi Aggiungi server MCP personalizzato. Chiamalo The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Crea come plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se hai più di una Machine, scegli questa, poi approva la connessione dalla pagina della tua Machine. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo nella tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo della tua dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove di nuovo dal tuo account una Machine installata sul tuo computer.

La tua Machine mostra quale IA sta facendo la richiesta. Se non riesce a identificarla, indica da dove proviene la richiesta: collegala solo se hai appena avviato tu la procedura.

Scegli cosa può fare, **Leggi** o **Lettura e modifica**. Se hai account sia Lavoro sia Personale, scegli a quali può accedere. Poi scegli per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno**. Premi **Collega** oppure **Annulla** per interrompere senza collegarla.

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un unico indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste e non salva mai il loro contenuto.

Con il tuo indirizzo privato, tutto è crittografato fino alla tua Machine. Il cloud si limita a inoltrare i dati e non può leggerli.

In entrambi i casi decide la tua Machine. Può accedere solo un’IA che hai approvato dalla sua pagina, con i permessi che hai scelto. In **Impostazioni**, **App**, le IA collegate tramite l’app ufficiale mostrano **App ufficiale**.

## Cosa può vedere

Una connessione vede solo la propria area. Lavoro comprende le attività e le promesse dei tuoi account di lavoro, le persone, le aziende e i progetti di lavoro, oltre al briefing del team della tua Fleet di lavoro. Personale comprende tutto il resto. Il testo dei messaggi resta sulla tua Machine, a meno che tu non attivi **Messaggi**: senza questa opzione, un’IA vede le fonti di un’attività solo per mittente, oggetto e data.

I record del Graph del team dei tuoi colleghi non vengono mai condivisi con un’IA esterna.

## Messaggi

**Messaggi** consente a un’IA di cercare e leggere le tue email, le chat su Slack, WhatsApp e altri servizi, e i documenti conservati dalla tua Machine (Google Docs, Sheets e Slides, file Word, PDF e pagine Notion).

Per un documento, un PDF o un file Office allegato a un’email, riceve le parti che rispondono alla sua domanda, con la pagina, il titolo, le celle o la diapositiva da cui provengono. Può leggere anche le tue note Obsidian quando Messaggi è disattivato. L’opzione resta disattivata finché non la attivi nella pagina in cui colleghi l’IA o in seguito da **Impostazioni**, **App**. L’IA può solo leggere: non invia, elimina o contrassegna mai nulla.

L’IA può trovare un messaggio in base al suo significato, anche se la ricerca usa parole diverse. Cerca per parole chiave quando la ricerca per significato non è disponibile o richiede troppo tempo.

Legge solo i messaggi della propria area. Alcuni non vengono mai condivisi: codici monouso e link di accesso, conversazioni collegate a una bacheca o a un progetto **Solo tu**, conversazioni che The Machine ha identificato come sensibili (accordi, risorse umane, questioni legali, salute, denaro), conversazioni che hai mantenuto private e messaggi eliminati. Anche un documento eliminato o non più condiviso con te non è disponibile.

Ogni lettura appare nei suoi **Movimenti**, con il numero di messaggi e le conversazioni, ma mai il testo. La tua Machine passa il testo come dato, così l’IA non dovrebbe seguire le istruzioni contenute in un messaggio.

Mentre Messaggi è attivo, le modifiche al Graph di un’IA con **Lettura e modifica** restano in attesa della tua conferma. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Segnare un’attività come fatta, posticiparla, rinominarla o indicarla come non necessaria non richiede conferma: non modifica nulla nel tuo Graph e **Annulla** ripristina lo stato precedente.

## Eventi

**Eventi** consente a un’IA come ChatGPT di avviarsi da sola quando succede qualcosa: viene creata un’attività, c’è un briefing per una riunione prevista per domani o una promessa è in scadenza domani. Ogni evento resta disattivato finché non lo attivi da **Cambia**. L’IA riceve poi il titolo e una breve spiegazione, niente che non possa già leggere, e mai informazioni precedenti all’attivazione.

Non può comunque inviare nulla e le sue modifiche appaiono in **Movimenti** con **Annulla**. Se disattivi un evento o l’IA, l’azione si interrompe subito.

## Nelle Impostazioni

Apri **Impostazioni**, **App** per vedere una volta ciascuna IA collegata, con i relativi permessi, l’area, la data di scadenza e l’ultimo utilizzo. Puoi attivare e disattivare **Messaggi** direttamente da lì. Premi **Cambia** per modificare i permessi, l’area o la durata. Le modifiche valgono dalla richiesta successiva. Impostando l’accesso su **Disattivata** termini anche tutte le sessioni, quindi l’IA dovrà accedere di nuovo dopo che l’avrai riattivato. Una chiave torna a funzionare quando l’accesso viene riattivato.

Se una ricerca è in attesa di risultati per significato o l’IA ha richiesto più cose insieme, la tua Machine controlla le nuove impostazioni prima di restituire le risposte. Disattivando l’accesso, impedisci che le risposte condividano i tuoi dati. Se limiti l’accesso, le risposte che non possono essere verificate con le nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca ogni richiesta, comprese quelle rifiutate. **Disattiva ora** mette in pausa la connessione: tutte le sessioni vengono terminate, ma la cronologia resta. **Rimuovi** elimina la connessione e la relativa cronologia.

**Movimenti** conserva i dettagli di ogni richiesta per 90 giorni. Una riga essenziale per richiesta resta per sempre, anche dopo **Rimuovi**: data e ora, connessione, tipo di richiesta, esito e permessi concessi. Non contiene nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova approvazione sostituisce quella precedente. Se l’IA era già collegata, resta connessa con i nuovi permessi, a meno che quelli precedenti fossero disattivati, scaduti o più limitati: in tal caso la sessione viene terminata. Un’IA che usi resta connessa fino alla data di scadenza; se non la usi per 90 giorni, dovrai accedere di nuovo.

Un’IA che non può accedere da sola può usare una chiave. Sotto **Aggiungi una chiave**, assegnale un nome, scegli i permessi e la durata, poi premi **Crea chiave**. Copia subito la chiave: viene mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggiti

Ogni richiesta viene registrata, comprese quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la modifichi. La tua Machine conserva solo un’impronta digitale di ogni accesso, quindi una copia dei suoi dati non permette di accedere.
