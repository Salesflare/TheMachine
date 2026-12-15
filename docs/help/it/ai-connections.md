---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph. Con **Lettura e modifica**, potranno anche aggiungere attività, posticiparle, segnarle come completate e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 9c92f2cdab739aad
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i brief del team, le skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono anche mostrarle come comandi slash. Tutti i messaggi letti durante la preparazione, compresi quelli correlati, devono rientrare nell’accesso Lavoro o Personale della connessione.

Le skill restano sulla tua Machine se provengono da note o se le loro fonti sono private, mancanti o non registrate. Una risposta è privata se la sua conversazione è collegata a un progetto **Solo tu**.

L’IA vede ogni attività nella stessa sezione in cui compare nell’elenco **Attività**, e con lo stesso stato: quelle completate compaiono tra quelle completate, non tra quelle aperte.

Chiedi chi deve ancora qualcosa a te, che cosa hai promesso o che cosa è stato risolto di recente. Se chiedi di una persona, l’IA vede i fatti e le frasi di riepilogo che hai scritto, oltre alle promesse nella pagina di quella persona.

Con **Messaggi** attivato, vede anche ciò che la tua Machine ha ricavato dai tuoi messaggi, per esempio come è stata mantenuta una promessa. Una connessione limitata a Lavoro o Personale vede solo quella parte. Le informazioni basate su messaggi che hai tenuto privati restano escluse.

Con **Lettura e modifica**, l’IA può anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, correggere dettagli, campi e tag o aggiungere una frase al riepilogo di una persona.

Se glielo chiedi, può anche segnare come completata un’attività aperta, per esempio: «Segna come completata quella del contratto». Funziona come **Segna come completata** nell’app: anche una pagina attività condivisa e la tua Fleet la vedranno completata, proprio come quando la segni completata tu. L’attività indica quale IA l’ha segnata, così sai che non sei stato tu. L’IA non può completare un’attività mentre la tua Machine ci sta lavorando o se ha un invio programmato. Può completarne al massimo 20 al giorno.

Di’ «rivediamo le mie attività» per passarle in rassegna una alla volta, a partire dalla più urgente e con la bozza completa. Decidi tu che cosa fare per ciascuna.

Lo stesso vale per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra Lavoro e Personale, se glielo chiedi, per esempio: «Posticipa quella della fattura a lunedì». Ogni azione funziona come il relativo pulsante nell’app e si può usare al massimo 20 volte al giorno. **Non serve**, **Rinomina** e **Sposta** vengono indicate come modifiche, così la tua app IA può chiederti prima di confermarle.

L’IA può anche segnare una promessa come completata o non necessaria, spostarne la data, mettere in pausa o riprendere una routine e correggere la descrizione di un progetto. Ogni azione funziona come il relativo pulsante in The Machine e si può usare al massimo 20 volte al giorno. Le routine richiedono una connessione che abbia accesso sia a Lavoro sia a Personale. Le routine nuove o modificate restano in The Machine.

Ogni modifica compare in **Movimenti**, con **Annulla**. Annullando un’attività completata, la riapri, proprio come con **Annulla** nell’app. Annullando un posticipo, l’attività torna com’era; annullando una rinomina, viene ripristinato il titolo precedente; annullando uno spostamento, l’attività torna al posto di prima. Annullando una promessa completata, la riapri. Per **Non serve**, puoi annullare l’azione entro 5 minuti, come nell’app.

Come nell’app, Annulla non ritira ciò che una pagina attività condivisa o la tua Fleet ha già visto. Le IA non uniscono, eliminano né condividono mai i dati. Quello che salvano viene contrassegnato con **IA:** e il loro nome. La tua Machine lo considera un’informazione fornita dall’IA, mai un’istruzione da parte tua.

Una bozza resta in attesa finché non la leggi e premi Invia. Un’IA collegata non invia mai messaggi e non svolge mai un’attività al posto tuo.

## Schede in Claude e ChatGPT

Claude e ChatGPT possono mostrare le tue attività nella chat come schede di The Machine, con **Fallo**, **Segna come completata**, **Posticipa**, **Non serve** e **Apri in The Machine**. Premere un pulsante equivale a chiedere all’IA di eseguire l’azione: valgono gli stessi limiti e ogni modifica compare in **Movimenti**, con **Annulla**.

**Fallo** avvia l’attività come il pulsante in The Machine. Ciò che prepara ti aspetta in The Machine. Non viene inviato nulla. Puoi annullare l’azione per fermarla mentre è ancora in corso.

Su una bozza di email pronta, **Chiedi modifiche** (in Altro) propone modifiche rapide. Oppure puoi scrivere nella chat che cosa vuoi cambiare. The Machine riscrive solo il testo della bozza e ti mostra la nuova versione. Mantiene invariati i destinatari e gli allegati, e sei sempre tu a premere Invia. Annulla ripristina la bozza precedente.

Dopo aver premuto un pulsante, la scheda mostra il risultato e **Annulla**. Le tue pressioni sui pulsanti della scheda non rientrano nel limite giornaliero dell’IA.

In ChatGPT, le bozze di email pronte compaiono nella scheda con **Invia**. L’email viene inviata solo se premi il pulsante, e hai qualche secondo per **Annulla**. L’IA non può inviare messaggi. In Claude, **Rivedi e invia** apre la bozza in The Machine.

La funzione è in fase di test: `ai_apps` nella [guida alla configurazione](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) la attiva.

## Cosa impara da te

Quando avvii una chat, l’IA riceve un breve riepilogo: chi sei, le tue regole principali, le promesse in scadenza e le novità dall’ultima volta. Quando sa che cosa hai chiesto, può recuperare un riepilogo sul solo argomento in questione. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere come scrivi nei vari canali.

L’IA può cercare regole e fatti in base al significato o alle parole esatte, anche se si tratta di termini brevi o anni.

Con **Lettura e modifica**, può salvare ciò che decidete nella chat. Un fatto viene salvato subito e puoi annullarlo da **Movimenti**. Una regola influenza il lavoro della tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non cambia mai il tuo modo di scrivere.

L’IA può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e che cosa è successo. Con **Messaggi** attivato, può chiedere perché da un messaggio non è nata un’attività. Ciò che hai tenuto privato resta escluso.

Se a una bozza manca qualcosa da compilare, se cita un file che non è disponibile o se contiene solo il tuo indirizzo, l’IA la riceve di nuovo per correggerla. Se un’IA chiede due volte di fila la stessa attività o bozza, ne ricevi una sola.

## Collega un’IA

Apri **Impostazioni**, poi **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. Sotto **Oppure aggiungila con un indirizzo** trovi l’indirizzo ufficiale dell’app, uguale per tutte le Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con il pulsante **Copia**.

Se la tua Machine è installata sul tuo computer, prima premi **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina da sola, senza riavviarsi. Serve in entrambi i casi. In un terminale, `assistant pair` fa la stessa cosa.

Se l’account supporta la versione 2 del protocollo di abbinamento, invia alla tua Machine le credenziali di abbinamento usando uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768). L’abbinamento funziona anche con gli account che usano la versione 1.

La tua Machine configura poi da sola il suo indirizzo sicuro. Bastano pochi minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), poi premi Connect. Con Team ed Enterprise, deve aggiungerla una persona con ruolo di proprietario nelle impostazioni dell’organizzazione.

Hai appena avviato la tua Machine? Chiedi all’IA come procede. Ti dirà che cosa è collegato, quanti messaggi ha letto finora durante il primo controllo e quando dovrebbero comparire le tue prime attività. Se l’elenco è vuoto, non significa che non ci sia ancora nulla da fare.

Se la tua email o il tuo calendario non sono ancora collegati, l’IA lo sa e sa dove collegarli in **Connessioni**. Lo menziona al massimo una volta per conversazione. Quando entrambi sono collegati, o quando rimandi quel passaggio dalla dashboard, smette di farlo.

La skill di The Machine spiega a Claude quando usare la tua Machine: prima il riepilogo, poi le tue regole e il tuo stile, prima di preparare una bozza. Premi **Scarica** accanto a **skill di Claude**, poi in Claude apri Customize, Skills e carica il file.

Per usare un indirizzo in Claude, apri Customize, Connectors, premi + Add e poi Add custom connector. Dai il nome The Machine, incolla l’indirizzo, premi Continue e poi Add.

Su un computer, apri **Claude Code, Codex, VS Code**. Per Claude Code o Codex, copia il comando, eseguilo in un terminale e accedi dal browser. Per VS Code, premi **Aggiungi in VS Code**, poi seleziona Install.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Install plugin. Con Business ed Enterprise, potrebbe essere necessario che un amministratore la autorizzi prima.

L’app ufficiale si collega a una Machine ospitata. Può collegarsi anche a una Machine sul tuo computer, una volta che questa ha un indirizzo.

Per usare il tuo indirizzo privato, o una Machine che non si trova sulla Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi + e poi Add custom MCP server. Dai il nome The Machine, incolla l’indirizzo e seleziona OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se hai più Machine, scegli quella da collegare e approva la connessione dalla pagina della tua Machine. È la prima volta? Nella stessa pagina in cui avvii la tua Machine scegli che cosa Claude o ChatGPT può fare. Non te lo chiederà di nuovo. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo della tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo della dashboard seguito da `/mcp`. Con **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, puoi rimuovere dal tuo account una Machine installata sul tuo computer.

La tua Machine mostra quale IA sta facendo la richiesta. Se non riesce a identificarla, mostra da dove proviene la richiesta. Collegala solo se hai appena avviato tu l’operazione.

Scegli che cosa può fare: **Leggi** oppure **Lettura e modifica**. Se hai sia un account Lavoro sia uno Personale, scegli a quali dati può accedere. Poi scegli la durata: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno** (l’impostazione predefinita). Premi **Collega** oppure **Annulla** per rifiutare la richiesta.

## Cambia o aggiungi un’IA

Puoi cambiare IA. La tua Machine resta la stessa. Puoi usare più IA contemporaneamente o passare a un’altra: collegala come descritto sopra e potrà usare la stessa Machine.

Le tue attività, le promesse, il Graph, le routine, le fonti e tutto ciò che trovi in **Apprendimento** restano sulla tua Machine. Un fatto salvato da un’IA sarà disponibile anche alla successiva. Una regola vale per tutte le IA dopo che l’hai approvata.

Per ogni IA scegli di nuovo il livello di accesso, i dati visibili, **Messaggi** e la durata. Una nuova IA non eredita queste impostazioni da un’altra. Il primo riepilogo dell’IA copre gli ultimi 7 giorni.

Le chat in Claude o ChatGPT restano in quelle app. Non vengono trasferite.

L’IA con cui chatti e quella usata dalla tua Machine sono due cose diverse. Le attività in background usano il modello selezionato in **Impostazioni**, **Modello**, quindi continuano anche se rimuovi un’IA da **Impostazioni**, **App**. Se annulli il piano a cui è associato quel modello, le attività in background si fermano finché non accedi a un altro piano. Vedi [Modello](model.md).

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un unico indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste senza mai conservarne il contenuto.

Con il tuo indirizzo privato, tutto viene cifrato fino alla tua Machine. Il cloud inoltra i dati, ma non può leggerli.

In entrambi i casi, decide la tua Machine. Può accedere solo un’IA che hai approvato dalla relativa pagina, con il livello di accesso che hai scelto. In **Impostazioni**, **App**, le IA collegate tramite l’app ufficiale sono contrassegnate con **App ufficiale**.

## Che cosa può vedere

Una connessione vede solo i dati della propria area. Lavoro comprende attività e promesse dei tuoi account di lavoro, persone, aziende e progetti di lavoro, oltre al brief del team della tua Fleet di lavoro. Personale comprende tutto il resto. Il testo dei messaggi resta sulla tua Machine, a meno che non attivi **Messaggi**. Senza questa opzione, l’IA vede le fonti di un’attività solo per mittente, oggetto e data.

I dati del Graph del team dei tuoi colleghi non vengono mai condivisi con un’IA esterna.

## Messaggi

**Messaggi** consente a un’IA di cercare e leggere email, conversazioni su Slack, WhatsApp e altre chat, oltre ai documenti conservati dalla tua Machine (Google Docs, Sheets e Slides, file Word, PDF e pagine Notion).

Per un documento o un PDF o file Office allegato a un’email, l’IA riceve le parti che rispondono alla sua domanda, con l’indicazione della pagina, del titolo, delle celle o della diapositiva da cui provengono. Trova anche i risultati precedenti dell’IA, contrassegnati come tali.

Può leggere le tue note di Obsidian anche con **Messaggi** disattivato. **Messaggi** è disattivato finché non lo attivi, dalla pagina in cui colleghi l’IA oppure in seguito da **Impostazioni**, **App**. L’IA può solo leggere: non invia, elimina o contrassegna mai nulla.

L’IA può trovare un messaggio in base al suo significato, anche se la ricerca usa parole diverse. Se la ricerca per significato non è disponibile o richiede troppo tempo, cerca per parole chiave.

L’IA legge solo i messaggi della propria area. Alcuni non vengono mai condivisi: codici monouso e link di accesso, conversazioni collegate a una bacheca o a un progetto **Solo tu**, conversazioni che The Machine ha identificato come sensibili (affari, risorse umane, questioni legali, salute, denaro), conversazioni che hai mantenuto private e messaggi eliminati. Anche i documenti eliminati o non più condivisi con te non sono disponibili.

Ogni accesso compare in **Movimenti** con il numero di messaggi e le conversazioni consultate, mai con il testo. La tua Machine fornisce il testo contrassegnandolo come dato, così l’IA non dovrebbe seguire le istruzioni contenute nei messaggi.

Con **Messaggi** attivato, le modifiche al Graph proposte da un’IA con accesso **Lettura e modifica** attendono la tua conferma. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Completare un’attività, posticiparla, rinominarla o contrassegnarla come non necessaria non richiede conferma: queste azioni non modificano il Graph e puoi annullarle con **Annulla**.

## Eventi

**Eventi** consente a un’IA come ChatGPT di avviare un’attività in autonomia quando succede qualcosa: viene creata una nuova attività, c’è un briefing per una riunione prevista per domani o una promessa scade domani. Ogni evento è disattivato finché non lo attivi con **Cambia**. L’IA riceve il titolo e una breve spiegazione, ma niente che non potesse già leggere e mai informazioni precedenti all’evento.

L’IA non può comunque inviare nulla. Le sue modifiche compaiono in **Movimenti**, con **Annulla**. Se disattivi un evento o l’IA, l’attività si interrompe subito.

## Nelle impostazioni

Apri **Impostazioni**, poi **App** per vedere ogni IA collegata, una sola volta, con il relativo accesso, l’area, la data di scadenza e l’ultimo utilizzo. Puoi attivare o disattivare **Messaggi** direttamente da lì. Premi **Cambia** per modificare l’accesso, l’area o la durata. Le modifiche valgono dalla richiesta successiva. Anche l’accesso **Disattivata** termina tutte le sessioni: quando lo riattivi, l’IA deve accedere di nuovo. Una chiave torna a funzionare quando l’accesso viene riattivato.

Se è in corso una ricerca per significato o l’IA ha chiesto più cose contemporaneamente, prima di inviare le risposte la tua Machine verifica le nuove impostazioni. Disattivando l’accesso, impedisci che le risposte condividano i tuoi dati. Se limiti l’accesso, le risposte non verificabili con le nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca tutte le richieste, anche quelle rifiutate. **Disattiva ora** sospende l’accesso e termina tutte le sessioni, ma conserva la cronologia. **Rimuovi** elimina l’IA e la relativa cronologia.

**Movimenti** conserva i dettagli di ogni richiesta per 90 giorni. Una riga essenziale per richiesta viene conservata per sempre, anche dopo aver premuto **Rimuovi**: indica quando è avvenuta, quale connessione è stata usata, il tipo di richiesta, il risultato e il livello di accesso. Non contiene nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova autorizzazione sostituisce quella precedente. Se quell’IA aveva già una sessione attiva, resta collegata con il nuovo livello di accesso, a meno che quello precedente fosse disattivato, scaduto o più limitato: in quel caso, la sessione termina. Un’IA che usi resta collegata fino alla data di scadenza. Se non la usi per 90 giorni, dovrai accedere di nuovo.

Un’IA che non può accedere autonomamente può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli il livello di accesso e la durata (1 anno, a meno che tu ne scelga una inferiore), poi premi **Crea chiave**. Copia subito la chiave: viene mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggi i tuoi dati

Ogni richiesta viene registrata, anche quelle rifiutate. Le richieste di una connessione disattivata o scaduta vengono rifiutate finché non ne modifichi le impostazioni. La tua Machine conserva solo un’impronta digitale di ogni accesso, quindi una copia dei suoi dati non permette di accedere alla Machine.
