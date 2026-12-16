---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph. Con Lettura e modifica possono aggiungere attività, posticiparle, segnarle come completate e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 1c232e5ba3faf1c8
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i brief del team, le skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono anche mostrarle come comandi slash. Ogni messaggio letto durante la preparazione, compresi quelli correlati, deve rientrare nell’accesso Lavoro o Personale della connessione.

Le skill restano sulla tua Machine se provengono da note o se le relative fonti sono private, mancanti o non registrate. Una risposta è privata se la conversazione è collegata a un progetto **Solo tu**.

L’IA vede ogni attività nella stessa sezione in cui compare nell’elenco **Attività**, con lo stesso stato: quelle che risultano completate sono tra quelle completate, non tra quelle aperte.

Chiedi chi deve ancora qualcosa, cosa hai promesso o cosa è stato risolto di recente. Se chiedi di una persona, l’IA vede i fatti e le frasi di riepilogo che hai scritto, oltre alle promesse nella pagina di quella persona.

Se attivi **Messaggi**, l’IA vede anche ciò che la tua Machine ha ricavato dai tuoi messaggi, per esempio come è stata mantenuta una promessa. Una connessione limitata a Lavoro o Personale vede solo quella parte. Le informazioni basate su un messaggio che hai mantenuto privato non vengono condivise.

Con **Lettura e modifica**, l’IA può anche aggiungere un’attività o una bozza email e aggiornare il tuo Graph: salvare un fatto, aggiungere una persona o un’azienda, correggere dettagli, campi e tag oppure aggiungere una frase al riepilogo di una persona.

Se glielo chiedi, può anche segnare come completata un’attività aperta, per esempio: «segna come completata quella sul contratto». Funziona come **Segna come completata** nell’app: anche una pagina attività condivisa e la tua Fleet la vedranno come completata, proprio come quando la completi tu. Nell’attività è indicata l’IA che l’ha completata, così sai che non sei stata tu. L’IA non può completarla mentre la tua Machine ci sta lavorando o se è programmato un invio. Può completarne al massimo 20 al giorno.

Di’ «esaminiamo le mie attività» per affrontarle una alla volta, a partire dalla più urgente, con la bozza completa. Decidi tu cosa fare con ciascuna.

Lo stesso vale per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra Lavoro e Personale, quando lo chiedi, per esempio: «posticipa l’attività della fattura a lunedì». Ognuna funziona come il relativo pulsante nell’app, fino a 20 volte al giorno. Le modifiche con **Non serve**, **Rinomina** e **Sposta** vengono contrassegnate come tali, così l’app IA può chiederti di confermarle prima.

L’IA può anche segnare una promessa come completata o non necessaria, spostarne la data, mettere in pausa o riprendere una routine e correggere la descrizione di un progetto. Ogni azione funziona come il relativo pulsante in The Machine, fino a 20 volte al giorno. Per le routine serve una connessione che possa vedere sia Lavoro sia Personale. Le routine nuove o modificate restano in The Machine.

Ogni modifica compare in **Movimenti** con **Annulla**. Annullando un’attività segnata come completata, la riapri, proprio come con **Annulla** nell’app. Annullando un posticipo, l’attività torna com’era; annullando una rinomina, viene ripristinato il titolo precedente; annullando uno spostamento, l’attività torna dov’era. Annullando una promessa, la riapri. Puoi annullare **Non serve** per 5 minuti, come nell’app.

Come nell’app, annullare non cambia ciò che una pagina attività condivisa o la tua Fleet hanno già visto. L’IA non unisce, elimina né condivide mai record. Ciò che salva viene contrassegnato con **IA:** seguito dal suo nome, e la tua Machine lo considera un’affermazione dell’IA, mai un’istruzione tua.

Una bozza resta in attesa finché non la leggi e premi tu **Invia**. Un’IA collegata non invia mai messaggi e non svolge mai al posto tuo il lavoro di un’attività.

## Schede in Claude e ChatGPT

Claude e ChatGPT possono mostrare le tue attività nella chat come schede di The Machine, con **Fallo**, **Segna come completata**, **Posticipa** e **Non serve** su ciascuna, oltre a **Apri in The Machine**. Un pulsante fa ciò che farebbe una richiesta all’IA: si applicano gli stessi limiti e ogni modifica compare in **Movimenti** con **Annulla**.

**Fallo** avvia l’attività proprio come il pulsante in The Machine. Ciò che viene preparato ti aspetta in The Machine; non viene inviato nulla. Puoi annullare per interrompere l’attività mentre è ancora in corso.

Per una bozza email pronta, **Chiedi modifiche** (in Altro) propone alcune modifiche rapide. Oppure puoi dire nella chat cosa cambiare. The Machine riscrive solo il testo della bozza e ti mostra la nuova versione. Mantiene i destinatari e gli allegati, e sei sempre tu a premere **Invia**. Annulla ripristina la bozza precedente.

Dopo aver premuto un pulsante, la scheda mostra il risultato e **Annulla** è subito disponibile. I pulsanti che premi tu nella scheda non contano ai fini del limite giornaliero dell’IA.

In ChatGPT, una bozza email pronta compare nella scheda con **Invia**. Viene inviata solo quando premi il pulsante, e hai qualche secondo per **Annulla**. L’IA non può inviare messaggi. In Claude, **Rivedi e invia** apre la bozza in The Machine.

Questa funzione è in fase di sperimentazione: `ai_apps` nella [guida alla configurazione](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) la attiva.

## Cosa impara da te

Quando inizia una chat, l’IA riceve un breve riepilogo: chi sei, le tue regole principali, le promesse in scadenza e cosa è cambiato dall’ultima volta. Quando capisce cosa hai chiesto, può ottenere un riepilogo solo su quell’argomento. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere come scrivi in ogni canale. Se attivi **Messaggi**, può anche consultare ciò che hai scritto di recente a una persona, così la bozza che prepara per lei rispecchia il tuo stile.

L’IA può cercare regole e fatti per significato o con parole esatte, compresi termini brevi e anni.

Con **Lettura e modifica**, può salvare ciò che definisci nella chat. Un fatto viene salvato subito, con **Annulla** in **Movimenti**. Una regola guida il lavoro della tua Machine, quindi resta in attesa in **Apprendimento** finché non premi **Approva** o **Scarta**. Non cambia mai il tuo modo di scrivere.

L’IA può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e cosa ne è stato. Se attivi **Messaggi**, può chiedere perché da un messaggio non è nata un’attività. Ciò che hai mantenuto privato non viene condiviso.

Una bozza con qualcosa da completare, un file citato ma non disponibile o solo il tuo indirizzo tra i destinatari viene rimandata all’IA perché la corregga. Se un’IA chiede due volte di seguito la stessa attività o bozza, ne ricevi una sola.

## Collega un’IA

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. Sotto **Oppure aggiungila con un indirizzo** trovi l’indirizzo unico dell’app ufficiale per ogni Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con **Copia**.

Se usi una Machine sul tuo computer, prima premi **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina da sola, senza riavviarsi. Serve per entrambi i metodi. In un terminale, `assistant pair` fa la stessa cosa.

Se l’account supporta la versione 2 del protocollo di abbinamento, invia alla tua Machine le credenziali di abbinamento usando uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768). L’abbinamento funziona anche con gli account che usano la versione 1.

La tua Machine configura poi da sola il suo indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), quindi premi Connect. Nei piani Team ed Enterprise, l’owner lo aggiunge nelle impostazioni dell’organizzazione.

Hai appena avviato la tua Machine? Chiedi all’IA come procede. Ti dirà cosa è collegato, quanti messaggi ha letto finora al primo controllo e più o meno quando saranno disponibili le tue prime attività. Se in quel momento l’elenco è vuoto, non significa che non ci sia ancora nulla di cui occuparti.

Se la posta o il calendario non sono ancora collegati, l’IA lo sa e sa anche dove collegarli in **Connessioni**. Te lo ricorda al massimo una volta per conversazione. Quando entrambi sono collegati, o se rimandi il passaggio dalla dashboard, smette di ricordartelo.

La skill di The Machine indica a Claude quando usare la tua Machine: prima il riepilogo, poi le tue regole e il tuo stile, prima di scrivere qualsiasi cosa. Premi **Scarica** accanto a **skill di Claude**, poi in Claude apri Customize, Skills e caricala.

Per usare un indirizzo in Claude, invece, apri Customize, Connectors, premi + Add e poi Add custom connector. Chiamalo The Machine, incolla l’indirizzo, premi Continue e poi Add.

Su un computer, apri **Claude Code, Codex, VS Code**. Per Claude Code o Codex, copia il comando, eseguilo in un terminale e accedi nel browser. Per VS Code, premi **Aggiungi in VS Code**, poi Install.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Install plugin. Nei piani Business ed Enterprise, potrebbe essere necessario che un amministratore lo abiliti prima.

L’app ufficiale si collega a una Machine ospitata e a una Machine sul tuo computer una volta che ha un indirizzo.

Per usare il tuo indirizzo privato o una Machine non collegata alla Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi +, poi Add custom MCP server. Chiamalo The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se ne hai più di una, scegli questa Machine, poi approva la richiesta dalla pagina della tua Machine. Se è la prima volta, scegli cosa può fare Claude o ChatGPT nella stessa pagina da cui avvii la tua Machine. Non te lo chiederà di nuovo. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Le IA su un dispositivo nella tua rete privata (Tailscale), come Claude Code o Cursor, possono usare anche l’indirizzo della dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove dal tuo account una Machine sul tuo computer.

Se usi una Machine sul tuo computer, quando approvi un’IA si apre la pagina della tua dashboard, quindi il browser deve essere connesso alla tua rete Tailscale. Per approvare da qualsiasi browser, esegui `assistant passkey` sul computer su cui è in esecuzione la tua Machine e aggiungi una passkey. Con **Collega** ti verrà chiesta la passkey. `assistant passkey reset` la rimuove; le IA collegate restano collegate. Non è ancora stato testato su Mac o Windows.

La tua Machine mostra quale IA sta inviando la richiesta. Se non riesce a identificarla, mostra da dove proviene la richiesta: collegala solo se hai appena avviato tu la procedura.

Scegli cosa può fare: **Leggi** o **Lettura e modifica**. Se hai account Lavoro e Personale, scegli cosa può vedere; altrimenti vede entrambi. Poi scegli per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno** (l’impostazione predefinita). Premi **Collega** oppure **Annulla** per rifiutare la richiesta senza condividere nulla.

## Cambia o aggiungi un’IA

Puoi cambiare IA, ma la tua Machine resta la stessa. Puoi usarne diverse contemporaneamente o passare a un’altra: collegala come descritto sopra e potrà usare la stessa Machine.

Le tue attività, promesse, Graph, routine, fonti e tutto ciò che trovi in **Apprendimento** restano sulla tua Machine. Un fatto salvato da un’IA sarà disponibile anche alla successiva. Una regola vale per tutte le IA non appena la approvi.

Per ogni IA scegli di nuovo l’accesso, cosa può vedere, **Messaggi** e la durata. Una nuova IA non eredita mai queste impostazioni da un’altra. Il primo riepilogo copre gli ultimi 7 giorni.

Le chat in Claude o ChatGPT restano in quelle app. Non vengono trasferite.

L’IA con cui chatti e quella su cui si basa la tua Machine sono due cose distinte. Le attività in background usano il modello in **Impostazioni**, **Modello**, quindi continuano anche se rimuovi un’IA da **Impostazioni**, **App**. Se annulli il piano usato da quel modello, le attività in background si interrompono finché non accedi a un altro piano. Consulta [Modello](model.md).

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un solo indirizzo per tutti, e il tuo account individua la tua Machine. Il nostro cloud inoltra le richieste senza mai salvarne il contenuto.

Con il tuo indirizzo privato, tutto è crittografato fino alla tua Machine. Il cloud si limita a inoltrarlo e non può leggerlo.

In entrambi i casi decide la tua Machine. Può accedere solo un’IA che hai approvato nella relativa pagina, con i permessi che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale mostra **App ufficiale**.

## Cosa può vedere

Una connessione vede solo la propria area. Lavoro comprende attività e promesse degli account di lavoro, persone, aziende e progetti di lavoro, oltre al brief del team della tua Fleet di lavoro. Personale comprende tutto il resto. Il testo dei messaggi resta sulla tua Machine, a meno che non attivi **Messaggi**: senza questa opzione, l’IA vede le fonti di un’attività solo per mittente, oggetto e data.

I record del Graph del team delle altre persone non vengono mai condivisi con un’IA esterna.

## Messaggi

**Messaggi** consente all’IA di cercare e leggere email, messaggi su Slack, WhatsApp e altre chat, note delle riunioni e documenti conservati dalla tua Machine (Google Docs, Sheets e Slides, file Word, PDF, pagine Notion).

Per un documento o un PDF o file Office allegato a un’email, l’IA riceve le parti che rispondono alla sua domanda, con l’indicazione della pagina, del titolo, delle celle o della diapositiva da cui provengono. Trova anche i risultati precedenti dell’IA, contrassegnati come tali.

L’IA può leggere le tue note di Obsidian anche con Messaggi disattivato. Messaggi è disattivato finché non lo attivi nella pagina in cui colleghi l’IA o in seguito da **Impostazioni**, **App**. L’IA può solo leggere: non invia, elimina né contrassegna nulla.

L’IA può trovare un messaggio in base al significato, anche se la ricerca usa parole diverse. Se la ricerca per significato non è disponibile o richiede troppo tempo, cerca per parole chiave.

Le note delle riunioni comprendono quelle che hai aggiunto a una riunione, quelle scritte da The Machine e quelle di Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Le trascrizioni non vengono mai condivise, né vengono condivise le note di una riunione che l’IA potrebbe non vedere.

L’IA legge solo i messaggi della propria area. Alcuni non vengono mai condivisi: codici monouso e link di accesso; conversazioni collegate a una bacheca o a un progetto **Solo tu**; conversazioni che The Machine ha identificato come sensibili (trattative, risorse umane, questioni legali, salute, denaro); conversazioni che hai mantenuto private e messaggi eliminati. Anche un documento eliminato o non più condiviso con te non è più disponibile.

Ogni lettura compare in **Movimenti** con il numero di messaggi e le conversazioni consultate, mai con il testo. La tua Machine passa il testo all’IA contrassegnandolo come dato, così l’IA non dovrebbe seguire le istruzioni contenute in un messaggio.

Quando Messaggi è attivo, le modifiche al Graph proposte da un’IA con **Lettura e modifica** restano in attesa della tua approvazione. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Completare, posticipare, rinominare o contrassegnare un’attività come non necessaria non richiede conferma: non modifica nulla nel tuo Graph e puoi annullare con **Annulla**.

## Eventi

**Eventi** consente a un’IA come ChatGPT di avviarsi da sola quando succede qualcosa: per una nuova attività, per preparare il riepilogo di una riunione del giorno dopo o per una promessa in scadenza il giorno dopo. Ogni evento è disattivato finché non lo attivi con **Cambia**. L’IA riceve il titolo e una breve spiegazione, ma nessuna informazione che non potesse già leggere e mai informazioni precedenti all’evento.

L’IA non può comunque inviare nulla e le sue modifiche compaiono in **Movimenti** con **Annulla**. Se disattivi un evento o l’IA, l’evento si interrompe subito.

## In Impostazioni

Apri **Impostazioni**, **App** per vedere ogni IA collegata, una sola volta, con i relativi permessi, area, data di scadenza e ultimo utilizzo. Puoi attivare o disattivare **Messaggi** direttamente da lì. Premi **Cambia** per modificare i permessi, l’area o la durata. Le modifiche si applicano alla richiesta successiva. Se imposti l’accesso su **Disattivata**, vengono chiuse anche tutte le sessioni di accesso, quindi l’IA dovrà accedere di nuovo quando lo riattivi. Una chiave torna a funzionare quando l’accesso viene riattivato.

Se è in attesa una ricerca per significato o l’IA ha chiesto più cose contemporaneamente, prima di restituire le risposte la tua Machine controlla le nuove impostazioni. Disattivando l’accesso, impedisci che le risposte condividano i tuoi dati. Se limiti l’accesso, le risposte che non possono essere verificate con le nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca tutte le richieste, comprese quelle rifiutate. **Disattiva ora** mette in pausa l’IA: tutte le sessioni di accesso vengono chiuse, ma la cronologia resta. **Rimuovi** la elimina insieme alla cronologia.

**Movimenti** conserva i dettagli di ogni richiesta per 90 giorni. Una riga essenziale per ogni richiesta resta per sempre, anche dopo aver premuto **Rimuovi**: data, connessione, tipo di richiesta, risultato e permessi utilizzati. Non contiene nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova approvazione sostituisce quella precedente. Se l’IA era già collegata, resta collegata con i nuovi permessi, a meno che quelli precedenti fossero disattivati, scaduti o più limitati: in tal caso, la sessione viene chiusa. Un’IA che usi resta collegata fino alla data di scadenza; se non la usi per 90 giorni, dovrai accedere di nuovo.

Un’IA che non può accedere da sola può usare una chiave. Sotto **Aggiungi una chiave**, assegnale un nome, scegli i permessi e la durata (1 anno, a meno che tu non scelga un periodo più breve), poi premi **Crea chiave**. Copia subito la chiave: viene mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggi i tuoi dati

Ogni richiesta viene registrata, comprese quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la modifichi. La tua Machine conserva solo un’impronta di ogni sessione di accesso, quindi una copia dei suoi dati non permette di accedere.
