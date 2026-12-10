---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph. Con Lettura e modifica possono aggiungere attività, posticiparle o segnarle come fatte e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: cb9160e823a7114e
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i brief del team, le skill attive e le persone e aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono anche mostrarle come comandi slash. Ogni messaggio letto durante la preparazione, compresi quelli correlati, deve rientrare nell’accesso Work o Personal della connessione.

Le skill restano sulla tua Machine se provengono da note o se le loro fonti sono private, mancanti o non registrate. Una risposta è privata se la relativa conversazione è collegata a un progetto **Solo tu**.

Vedono ogni attività nella sezione in cui compare nel tuo elenco **Attività**, con lo stesso stato: quelle che sembrano completate sono insieme a quelle completate, non a quelle aperte.

Con **Lettura e modifica** possono anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, correggere dettagli, campi e tag o aggiungere una riga al riepilogo di una persona.

Se glielo chiedi, possono anche segnare come fatta un’attività aperta, per esempio: «segna come fatta quella del contratto». Funziona come **Segna come fatta** nell’app: anche una pagina attività condivisa e la tua Fleet la vedono come fatta, proprio come quando la segni come fatta tu. L’attività indica quale IA l’ha segnata, così sai che non sei stato tu. Non possono segnare un’attività come fatta mentre la tua Machine ci sta lavorando o quando è programmato un invio, e possono farlo al massimo 20 volte al giorno.

Lo stesso vale per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra Work e Personal, se lo chiedi, per esempio: «posticipa a lunedì quella della fattura». Ognuna funziona come il relativo pulsante nell’app, al massimo 20 volte al giorno. Le modifiche Non serve, Rinomina e Sposta vengono segnalate, così la tua app IA può chiederti prima di confermarle.

Possono anche segnare una promessa come mantenuta o non necessaria, spostarne la data, sospendere o riprendere una routine e correggere la descrizione di un progetto. Ognuna funziona come il relativo pulsante in The Machine, al massimo 20 volte al giorno. Per le routine serve una connessione che abbia accesso sia a Work che a Personal. Le routine nuove o modificate restano in The Machine.

Ogni modifica compare in **Movimenti** con **Annulla**. Annullando un’attività segnata come fatta, questa si riapre, proprio come con **Annulla** nell’app. Annullando un rinvio, l’attività torna com’era; annullando una rinomina, viene ripristinato il titolo precedente; annullando uno spostamento, l’attività torna al posto di prima. Annullando una promessa, questa si riapre. Per Non serve puoi annullare per 5 minuti, come nell’app.

Come nell’app, Annulla non cambia ciò che una pagina attività condivisa o la tua Fleet hanno già visto. Non uniscono, eliminano né condividono mai i record. Ciò che salvano è contrassegnato con **IA:** e il loro nome, e la tua Machine lo considera una loro affermazione, mai un’istruzione per te.

Una bozza resta in attesa finché non la leggi e premi tu stesso Invia. Un’IA collegata non invia mai messaggi e non svolge mai un’attività al posto tuo.

## Cosa impara da te

Quando inizia una chat, l’IA riceve un breve riepilogo: chi sei, le tue regole principali, le promesse in scadenza e cosa è cambiato dalla sua ultima visita. Dopo aver capito cosa hai chiesto, può ricevere un riepilogo solo su quell’argomento. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere come scrivi in ogni canale.

L’IA può cercare regole e fatti per significato o con parole esatte, compresi termini brevi e anni.

Con **Lettura e modifica**, può salvare ciò che hai definito nella chat. Un fatto viene salvato subito, con **Annulla** in **Movimenti**. Una regola guida il lavoro della tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non modifica mai il tuo modo di scrivere.

Può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e cosa ne è stato. Se **Messaggi** è attivo, può chiedere perché da un messaggio non è nata un’attività. Ciò che hai mantenuto privato resta escluso.

Una bozza con qualcosa da completare, un file menzionato ma non disponibile o solo il tuo indirizzo viene rimandata all’IA perché la corregga. Se un’IA chiede due volte di seguito la stessa attività o bozza, ne ricevi una sola.

## Collega un’IA

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. In **Oppure aggiungila con un indirizzo** trovi l’indirizzo ufficiale dell’app, uguale per ogni Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con **Copia**.

Su una Machine installata sul tuo computer, premi prima **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina da sola, senza riavviarsi. Serve in entrambi i casi.

Quando l’account supporta la versione 2 del protocollo di abbinamento, invia alla tua Machine le credenziali di abbinamento usando uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768). L’abbinamento funziona anche con gli account che usano la versione 1.

La tua Machine configura poi da sola il suo indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), quindi premi Connetti. Con Team ed Enterprise, un proprietario aggiunge l’app nelle impostazioni dell’organizzazione.

La skill di The Machine indica a Claude quando usare la tua Machine: prima il riepilogo, poi le tue regole e il tuo stile, prima di scrivere qualsiasi cosa. Premi **Scarica** accanto a **skill di Claude**, poi in Claude apri Customize, Skills e caricala.

Per usare un indirizzo in Claude, invece, apri Customize, Connectors, premi + Add, poi Add custom connector. Chiamalo The Machine, incolla l’indirizzo, premi Continue e poi Add.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Install plugin. Con Business ed Enterprise, potrebbe essere necessario che un amministratore lo consenta prima.

L’app ufficiale si collega a una Machine ospitata e a una Machine sul tuo computer, una volta che ha un indirizzo.

Per il tuo indirizzo privato o una Machine che non si trova sulla Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi +, poi Add custom MCP server. Chiamalo The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se hai più Machine, scegli questa e poi approva la connessione nella pagina della tua Machine. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo nella tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo della dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove dal tuo account una Machine installata sul tuo computer.

La tua Machine mostra quale IA sta facendo la richiesta. Se non riesce a identificarla, mostra da dove proviene la richiesta: collegala solo se hai appena avviato tu la procedura.

Scegli cosa può fare, **Leggi** o **Lettura e modifica**. Se hai account Work e Personal, scegli a quali può accedere. Poi scegli per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno**. Premi **Collega** oppure **Annulla** per rifiutare la richiesta.

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un solo indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste e non ne memorizza mai il contenuto.

Con il tuo indirizzo privato, tutto è crittografato fino alla tua Machine. Il cloud si limita a inoltrarlo e non può leggerlo.

In entrambi i casi decide la tua Machine. Può accedere solo un’IA che hai approvato nella sua pagina, con i permessi che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale mostra **App ufficiale**.

## Cosa può vedere

Una connessione vede solo la propria area. Work include le attività e le promesse dei tuoi account di lavoro, i contatti di lavoro, le aziende, i progetti e il brief del team della tua Fleet di lavoro. Personal include tutto il resto. Il testo dei messaggi resta sulla tua Machine, a meno che tu non attivi **Messaggi**: senza questa opzione, l’IA vede solo mittente, oggetto e data delle fonti di un’attività.

I record del Team Graph dei tuoi colleghi non vengono mai inviati a un’IA esterna.

## Messaggi

**Messaggi** consente a un’IA di cercare e leggere le tue email, i messaggi Slack, WhatsApp e le altre chat. È disattivata finché non la attivi, nella pagina in cui colleghi l’IA o in seguito da **Impostazioni**, **App**. L’IA può solo leggere: non invia, elimina né contrassegna nulla.

L’IA può trovare un messaggio in base al suo significato, anche se la ricerca usa parole diverse. Cerca per parole chiave quando la ricerca per significato non è disponibile o richiede troppo tempo.

Legge solo i messaggi della propria area. Alcuni messaggi non vengono mai inviati: i codici monouso e i link di accesso, le conversazioni collegate a una bacheca o a un progetto **Solo tu**, quelle che The Machine ha giudicato sensibili (affari, risorse umane, questioni legali, salute, denaro), quelle che hai mantenuto private e i messaggi eliminati.

Ogni lettura compare in **Movimenti** con il numero di messaggi e le conversazioni interessate, mai il testo. La tua Machine invia il testo contrassegnandolo come dato, così l’IA non dovrebbe seguire le istruzioni contenute in un messaggio.

Mentre Messaggi è attivo, le modifiche al Graph di un’IA con **Lettura e modifica** restano in attesa della tua approvazione. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Segnare un’attività come fatta, posticiparla, rinominarla o contrassegnarla come non necessaria non richiede conferma: non modifica nulla nel tuo Graph e **Annulla** ripristina lo stato precedente.

## Eventi

**Eventi** consente a un’IA, come ChatGPT, di avviarsi da sola quando succede qualcosa: una nuova attività, il briefing di una riunione per domani o una promessa in scadenza domani. Ogni evento è disattivato finché non lo attivi da **Cambia**. L’IA riceve il titolo e una breve spiegazione del motivo, niente che non potesse già leggere e mai informazioni precedenti all’attivazione.

L’IA non può comunque inviare nulla e le sue modifiche compaiono in **Movimenti** con **Annulla**. Se disattivi un evento o l’IA, l’evento si interrompe subito.

## Nelle Impostazioni

Apri **Impostazioni**, **App** per vedere una volta ciascuna IA collegata, insieme ai relativi permessi, area, data di scadenza e ultimo utilizzo. Puoi attivare o disattivare **Messaggi** direttamente qui. Premi **Cambia** per modificare i permessi, l’area o la durata. La modifica si applica alla chiamata successiva. Impostando l’accesso su **Disattivata**, si chiudono anche tutte le sessioni: quando lo riattivi, l’IA deve accedere di nuovo. Una chiave torna a funzionare quando riattivi l’accesso.

Se una ricerca è in attesa dei risultati per significato o l’IA ha chiesto più cose insieme, la tua Machine controlla le nuove impostazioni prima di restituire le risposte. Disattivando l’accesso, impedisci che le risposte condividano i tuoi dati. Se limiti l’accesso, le risposte che non possono essere verificate in base alle nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca tutte le chiamate, anche quelle rifiutate. **Disattiva ora** sospende l’IA: tutte le sessioni vengono chiuse, ma la cronologia resta. **Rimuovi** la elimina insieme alla cronologia.

**Movimenti** conserva i dettagli di ogni chiamata per 90 giorni. Una riga essenziale per chiamata resta per sempre, anche dopo **Rimuovi**: quando è avvenuta, quale connessione, il tipo di chiamata, l’esito e i permessi disponibili. Non contiene nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova approvazione sostituisce quella precedente. Se l’IA aveva già effettuato l’accesso, resta collegata con i nuovi permessi, a meno che quelli precedenti non fossero disattivati, scaduti o più limitati: in quel caso, la sessione termina. Un’IA che usi resta collegata fino alla data di scadenza; se non la usi per 90 giorni, dovrai accedere di nuovo.

Un’IA che non può accedere da sola può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli i permessi e la durata, poi premi **Crea chiave**. Copia subito la chiave: viene mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggi il tuo account

Ogni chiamata viene registrata, anche quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la modifichi. La tua Machine conserva solo l’impronta digitale di ogni accesso, quindi una copia dei suoi dati non permette di accedere.
