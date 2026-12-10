---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph e, con **Lettura e modifica**, di aggiungere attività, posticiparle o segnarle come fatte, oltre ad apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 2c7ef6b8baeb9ee2
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i brief del team, le skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono anche mostrarle come comandi slash. Ogni messaggio letto durante la preparazione, inclusi quelli correlati, deve rientrare nell’accesso Lavoro o Personale del collegamento.

Le skill restano sulla tua Machine se provengono da note o se le relative fonti sono private, mancanti o non sono state registrate. Una risposta è privata se la sua conversazione è collegata a un progetto **Solo tu**.

L’IA vede ogni attività nella stessa lista **Attività** in cui la vedi tu, con lo stesso stato: quelle che risultano fatte sono tra quelle completate, non tra quelle aperte.

Con **Lettura e modifica**, può anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, correggere dettagli, campi e tag oppure aggiungere una riga al riepilogo di una persona.

Se glielo chiedi, può anche segnare come fatta un’attività aperta, per esempio: «Segna come fatta quella del contratto». Funziona come **Segna come fatto** nell’app: anche una pagina attività condivisa e la tua Fleet la vedono come completata, proprio come quando la segni come fatta tu. L’attività indica quale IA l’ha segnata, così sai che non sei stato tu. Non può segnare un’attività come fatta mentre la tua Machine ci sta lavorando o se è previsto un invio, e può farlo al massimo 20 volte al giorno.

Lo stesso vale per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra Lavoro e Personale, se glielo chiedi, per esempio: «Posticipa quella della fattura a lunedì». Ognuna di queste azioni funziona come il relativo pulsante nell’app, al massimo 20 volte al giorno. Le azioni Non serve, Rinomina e Sposta sono indicate come modifiche, così la tua app IA può chiederti di confermarle.

Può anche segnare una promessa come fatta o come non necessaria, spostarne la data, mettere in pausa o riprendere una routine e correggere la descrizione di un progetto. Ogni azione funziona come il relativo pulsante in The Machine, al massimo 20 volte al giorno. Per le routine serve un collegamento con accesso sia a Lavoro sia a Personale. Le routine nuove o modificate restano in The Machine.

Ogni modifica compare in **Movimenti** con **Annulla**. Annullare un’attività segnata come fatta la riapre, proprio come **Annulla** nell’app. Annullare un rinvio ripristina l’attività, annullare una rinomina ripristina il titolo precedente e annullare uno spostamento riporta l’attività dov’era. Annullare una promessa la riapre. Per **Non serve**, puoi usare Annulla per 5 minuti, come nell’app.

Come nell’app, Annulla non ritira ciò che una pagina attività condivisa o la tua Fleet hanno già visto. Le IA non uniscono, eliminano né condividono mai i record. Ciò che salvano è contrassegnato con **IA:** seguito dal loro nome, e la tua Machine lo considera una loro affermazione, mai una tua istruzione.

Una bozza resta in attesa finché non la leggi e premi Invia tu. Un’IA collegata non invia mai un messaggio e non svolge mai un’attività al posto tuo.

## Cosa impara da te

Quando inizia una chat, l’IA riceve un breve riepilogo: chi sei, le tue regole principali, le promesse in scadenza e cosa è cambiato dall’ultima volta. Una volta capito cosa hai chiesto, può ricevere un riepilogo limitato a quell’argomento. Può anche leggere ciò che contiene **Apprendimento**: le tue regole, le informazioni generali e il tuo modo di scrivere su ogni canale. Così scrive come scriveresti tu.

Con **Lettura e modifica**, può salvare ciò che definite durante la chat. Un fatto viene salvato subito, con **Annulla** in **Movimenti**. Una regola guida il lavoro della tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non modifica mai il tuo modo di scrivere.

Può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e cosa ne è stato. Con **Messaggi** attivo, può chiedere perché da un messaggio non è nata un’attività. Ciò che hai mantenuto privato resta escluso.

Una bozza con informazioni mancanti, un file menzionato ma non disponibile o solo il tuo indirizzo personale viene rimandata all’IA perché la corregga. Se un’IA chiede due volte di seguito la stessa attività o bozza, ne ricevi una sola.

## Collegane una

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. In **Oppure aggiungila con un indirizzo** trovi l’indirizzo unico dell’app ufficiale per ogni Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con **Copia**.

Su una Machine installata sul tuo computer, premi prima **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: verifica che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina da sola, senza riavviarsi. Serve in entrambi i casi.

Quando l’account supporta la versione 2 del protocollo di abbinamento, invia alla tua Machine le credenziali di abbinamento usando uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768). L’abbinamento funziona anche con gli account che usano la versione 1.

Poi la tua Machine configura da sola il proprio indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), quindi premi Connect. Con i piani Team ed Enterprise, un proprietario deve aggiungerla nelle impostazioni dell’organizzazione.

La skill di The Machine indica a Claude quando usare la tua Machine: prima il brief, poi le tue regole e il tuo stile, prima di scrivere qualsiasi bozza. Premi **Scarica** accanto a **skill di Claude**, poi in Claude apri Customize, Skills e caricala.

Per usare un indirizzo in Claude, apri Customize, Connectors, premi + Add, poi Add custom connector. Chiamalo The Machine, incolla l’indirizzo, premi Continue e poi Add.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), quindi premi Install plugin. Con i piani Business ed Enterprise, potrebbe essere necessario che un amministratore lo autorizzi prima.

L’app ufficiale raggiunge una Machine ospitata e anche una Machine sul tuo computer, una volta che ha il suo indirizzo.

Per usare il tuo indirizzo privato o una Machine che non è su Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi + e poi Add custom MCP server. Chiamalo The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se hai più di una Machine, scegli quale usare, poi approva il collegamento nella pagina della tua Machine. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo della tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo del dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove nuovamente dal tuo account una Machine installata sul tuo computer.

La tua Machine mostra quale IA sta facendo la richiesta. Se non riesce a identificarla, mostra da dove proviene la richiesta: collegala solo se hai appena avviato tu la procedura.

Scegli cosa può fare: **Leggi** o **Lettura e modifica**. Se hai sia un account Lavoro sia uno Personale, scegli cosa può vedere. Poi scegli per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno**. Premi **Collega** oppure **Annulla** per interrompere la procedura senza collegare nulla.

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un solo indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste e non conserva mai ciò che dicono.

Con il tuo indirizzo privato, i dati sono crittografati fino alla tua Machine. Il cloud li inoltra soltanto e non può leggerli.

In entrambi i casi decide la tua Machine. Può accedere solo un’IA che hai approvato nella sua pagina, con i permessi che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale mostra **App ufficiale**.

## Cosa può vedere

Un collegamento vede solo la propria area. Lavoro comprende le attività e le promesse dei tuoi account di lavoro, le persone, le aziende e i progetti di lavoro e il brief del team della tua Fleet di lavoro. Personale comprende tutto il resto. Il testo dei messaggi resta sulla tua Machine finché non attivi **Messaggi**: senza questa opzione, un’IA vede le fonti di un’attività solo in base a mittente, oggetto e data.

I record del Graph del team dei colleghi non vengono mai condivisi con un’IA esterna.

## Messaggi

**Messaggi** permette a un’IA di cercare e leggere le tue email, i messaggi Slack, WhatsApp e le altre chat. È disattivato finché non lo attivi, nella pagina in cui colleghi l’IA oppure più tardi in **Impostazioni**, **App**. L’IA può solo leggere: non invia, elimina né contrassegna nulla.

Legge solo i messaggi della propria area. Alcuni non vengono mai condivisi: codici monouso e link di accesso, conversazioni collegate a una bacheca o a un progetto **Solo tu**, conversazioni che The Machine considera sensibili (accordi, risorse umane, questioni legali, salute, denaro), conversazioni che hai mantenuto private e messaggi eliminati.

Ogni lettura compare in **Movimenti** con il numero di messaggi e le conversazioni consultate, ma mai con il testo. La tua Machine passa il testo all’IA contrassegnandolo come dato, così l’IA non dovrebbe seguire le istruzioni contenute in un messaggio.

Quando Messaggi è attivo, le modifiche al Graph fatte da un’IA con **Lettura e modifica** restano in attesa della tua approvazione. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Segnare un’attività come fatta, posticiparla, rinominarla o contrassegnarla come non necessaria non richiede conferma: non modifica nulla nel tuo Graph e **Annulla** ripristina lo stato precedente.

## Eventi

**Eventi** permette a un’IA come ChatGPT di avviarsi da sola quando succede qualcosa: viene creata un’attività, è previsto un briefing per una riunione di domani o una promessa scade domani. Ogni evento è disattivato finché non lo attivi in **Cambia**. L’IA riceve il titolo e una breve spiegazione, senza informazioni che non potesse già leggere e senza dati precedenti all’attivazione.

L’IA non può comunque inviare nulla e le sue modifiche compaiono in **Movimenti** con **Annulla**. Disattivando un evento o l’IA, l’esecuzione si interrompe subito.

## Nelle Impostazioni

Apri **Impostazioni**, **App** per vedere ogni IA che si è collegata, con i relativi permessi, area, data di scadenza e ultimo utilizzo. Puoi attivare o disattivare **Messaggi** direttamente da lì. Premi **Cambia** per modificare i permessi, l’area o la durata del collegamento. La modifica verrà applicata alla richiesta successiva. Impostare l’accesso su **Disattivata** termina anche tutte le sessioni, quindi l’IA dovrà accedere di nuovo dopo che lo avrai riattivato. Una chiave continua a funzionare quando viene riattivata.

**Movimenti** elenca ogni richiesta, comprese quelle rifiutate. **Disattiva ora** mette in pausa l’IA: tutte le sessioni terminano, ma la cronologia resta. **Rimuovi** elimina l’IA e la relativa cronologia.

**Movimenti** conserva i dettagli di ogni richiesta per 90 giorni. Una riga essenziale per ogni richiesta resta per sempre, anche dopo aver premuto **Rimuovi**: data e ora, collegamento, tipo di richiesta, esito e permessi concessi. Non contiene nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova autorizzazione sostituisce quella precedente. Se l’IA era già connessa, resta collegata con i nuovi permessi, a meno che quelli precedenti fossero disattivati, scaduti o più limitati: in tal caso la sessione termina. Un’IA che usi resta collegata fino alla data di scadenza; se non la usi per 90 giorni, dovrai accedere di nuovo.

Un’IA che non può accedere da sola può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli i permessi e la durata, poi premi **Crea chiave**. Copia subito la chiave: verrà mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggi i tuoi dati

Ogni richiesta viene registrata, comprese quelle rifiutate. Una volta scaduto o disattivato il collegamento, le richieste vengono rifiutate finché non lo modifichi. La tua Machine conserva solo un’impronta digitale di ogni accesso, quindi una copia dei suoi dati non permette di accedere.
