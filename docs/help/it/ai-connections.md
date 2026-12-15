---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph. Con **Lettura e modifica**, possono anche aggiungere attività, posticiparle, segnarle come fatte e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 630f9099602c1512
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i brief del team, le skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una indicando il nome. Le app che supportano i prompt MCP possono mostrarle anche come comandi slash. Tutti i messaggi letti durante la preparazione, compresi quelli correlati, devono rientrare nell’accesso Work o Personal della connessione.

Le skill restano sulla tua Machine se provengono da note o se le loro fonti sono private, mancanti o non registrate. Una risposta è privata se la relativa conversazione è collegata a un progetto **Solo tu**.

L’IA vede ogni attività nella sezione in cui compare nell’elenco **Attività**, con lo stesso stato: quelle che risultano fatte compaiono tra quelle completate, non tra quelle aperte.

Puoi chiedere chi deve ancora qualcosa, che cosa hai promesso o che cosa si è risolto di recente. Se chiedi di una persona, l’IA vede i fatti e le righe di riepilogo che hai scritto, oltre alle promesse nella pagina di quella persona.

Se attivi **Messaggi**, l’IA vede anche ciò che la tua Machine ha ricavato dai tuoi messaggi, per esempio come si è mantenuta una promessa. Una connessione limitata a Work o Personal vede solo i contenuti di quell’area. Le informazioni basate su messaggi che hai tenuto privati non sono visibili.

Con **Lettura e modifica**, può anche aggiungere un’attività o una bozza email e aggiornare il tuo Graph: salvare un fatto, correggere dettagli, campi e tag oppure aggiungere una riga al riepilogo di una persona.

Se glielo chiedi, può anche segnare come fatta un’attività aperta, per esempio: «segna come fatta quella del contratto». Funziona come **Segna come fatta** nell’app: anche una pagina attività condivisa e la tua Fleet la vedono come fatta, proprio come quando la segni come fatta tu. L’attività indica quale IA l’ha segnata, così sai che non sei stato tu. L’IA non può segnarla come fatta mentre la tua Machine ci sta lavorando o se è previsto un invio programmato. Può farlo al massimo 20 volte al giorno.

Di’ «passiamo in rassegna le mie attività» per esaminarle una alla volta, partendo dalla più urgente e con la bozza completa. Decidi tu che cosa fare per ciascuna.

Lo stesso vale per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra Work e Personal, se glielo chiedi: «posticipa a lunedì quella della fattura». Ciascuna azione funziona come il relativo pulsante nell’app, con un limite di 20 al giorno per ciascuna. **Non serve**, **Rinomina** e **Sposta** sono contrassegnate come modifiche, così la tua app di IA può chiederti prima di confermarle.

L’IA può anche segnare una promessa come fatta o come non necessaria, spostarne la data, sospendere o riprendere una routine e correggere la descrizione di un progetto. Ogni azione funziona come il relativo pulsante in The Machine, con un limite di 20 al giorno per ciascuna. Per le routine serve una connessione che possa vedere sia Work sia Personal. Le routine nuove o modificate restano in The Machine.

Ogni modifica appare in **Movimenti** con **Annulla**. Annullando un’attività segnata come fatta, la riapri, proprio come con **Annulla** nell’app. Annullando un posticipo, l’attività torna allo stato precedente; annullando una rinomina, viene ripristinato il vecchio titolo; annullando uno spostamento, l’attività torna dov’era. Annullare una promessa la riapre. Per **Non serve**, puoi usare **Annulla** per 5 minuti, come nell’app.

Come nell’app, **Annulla** non ritira ciò che una pagina attività condivisa o la tua Fleet ha già visto. L’IA non unisce, elimina o condivide mai record. Ciò che salva è contrassegnato con **IA:** e il suo nome. La tua Machine lo considera un’affermazione dell’IA, mai un’istruzione per te.

Una bozza resta in attesa finché non la leggi e premi tu **Invia**. Un’IA collegata non invia mai messaggi e non svolge mai un’attività al posto tuo.

## Schede in Claude e ChatGPT

Claude e ChatGPT possono mostrare le tue attività nella chat come schede di The Machine, con **Fallo**, **Segna come fatta**, **Posticipa** e **Non serve** su ciascuna, oltre a **Apri in The Machine**. I pulsanti fanno ciò che faresti chiedendolo all’IA: si applicano gli stessi limiti e ogni modifica appare in **Movimenti** con **Annulla**.

**Fallo** avvia l’attività proprio come il pulsante in The Machine. Ciò che viene preparato ti aspetta in The Machine: non viene inviato nulla. **Annulla** interrompe l’attività mentre è ancora in corso.

Dopo aver premuto un pulsante, la scheda mostra il risultato e **Annulla** è subito disponibile. Le azioni che esegui tu sulla scheda non rientrano nel limite giornaliero dell’IA.

In ChatGPT, nella scheda compare un’email pronta con **Invia**. L’email viene inviata solo quando premi il pulsante e hai qualche secondo per usare **Annulla**. L’IA non può inviarla direttamente. In Claude, **Rivedi e invia** apre la bozza in The Machine.

Questa funzione è in fase di test: `ai_apps` nella [guida alla configurazione](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) la attiva.

## Cosa impara da te

Quando avvii una chat, l’IA riceve un breve riepilogo: chi sei, le tue regole principali, le promesse in scadenza e le novità dalla sua ultima visita. Una volta capito che cosa hai chiesto, può ricevere un riepilogo solo su quell’argomento. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere come scrivi in ogni canale.

L’IA può cercare regole e fatti per significato o usando le parole esatte, compresi termini brevi e anni.

Con **Lettura e modifica**, può salvare ciò che decidete nella chat. Un fatto viene aggiunto subito e puoi usare **Annulla** in **Movimenti**. Una regola influenza il lavoro della tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non cambia mai il tuo modo di scrivere.

Può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e che cosa ne è stato. Se **Messaggi** è attivo, può chiedere perché un messaggio non ha generato un’attività. Ciò che hai tenuto privato resta fuori.

Una bozza con campi ancora da compilare, un file menzionato ma non disponibile o una bozza con solo il tuo indirizzo viene rimandata all’IA perché la corregga. Se un’IA chiede due volte di seguito la stessa attività o bozza, ne ricevi una sola.

## Collega un’IA

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. Sotto **Oppure aggiungila con un indirizzo** trovi l’indirizzo dell’app ufficiale, `https://mcp.themachine.computer/mcp`, valido per ogni Machine, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, ciascuno con **Copia**.

Su una Machine installata sul tuo computer, premi prima **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina automaticamente, senza riavviarsi. Entrambi i metodi richiedono questo passaggio. In un terminale, `assistant pair` fa la stessa cosa.

Se l’account supporta la versione 2 del protocollo di abbinamento, invia alla tua Machine le credenziali di abbinamento usando uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768). L’abbinamento funziona anche con gli account che usano la versione 1.

La tua Machine configura poi automaticamente il suo indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** o apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), poi premi Connect. Con i piani Team ed Enterprise, deve aggiungerla una persona proprietaria nelle impostazioni dell’organizzazione.

Hai appena avviato la tua Machine? Chiedi all’IA come procede. Ti dirà che cosa è collegato, quanti messaggi ha letto finora durante il primo controllo e quando dovrebbero comparire le prime attività. Se l’elenco è vuoto, non significa che non ci sia ancora nulla da fare.

Se la posta o il calendario non sono ancora collegati, l’IA lo sa e sa dove collegarli in **Connessioni**. Lo menziona al massimo una volta per conversazione. Una volta collegati entrambi, o se rimandi quel passaggio dalla dashboard, smette di farlo.

La skill di The Machine indica a Claude quando usare la tua Machine: prima il riepilogo, poi le tue regole e il tuo stile, prima di preparare qualsiasi bozza. Premi **Scarica** accanto a **skill di Claude**, poi in Claude apri Customize, Skills e caricala.

Per usare invece un indirizzo in Claude, apri Customize, Connectors, premi + Add e poi Add custom connector. Chiamalo The Machine, incolla l’indirizzo, premi Continue e poi Add.

Su un computer, apri **Claude Code, Codex, VS Code**. Per Claude Code o Codex, copia il comando, eseguilo in un terminale e accedi nel browser. Per VS Code, premi **Aggiungi in VS Code** e poi Install.

Per ChatGPT, premi **Aggiungi in ChatGPT** o apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Install plugin. Con i piani Business ed Enterprise, potrebbe essere necessario che un amministratore la autorizzi prima.

L’app ufficiale si collega a una Machine ospitata e anche a una Machine sul tuo computer, una volta che questa ha un indirizzo.

Per usare il tuo indirizzo privato o una Machine che non è sulla Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi + e poi Add custom MCP server. Chiamalo The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se hai più di una Machine, scegli questa e approva la connessione dalla pagina della tua Machine. È la prima volta? Puoi scegliere che cosa Claude o ChatGPT possono fare dalla stessa pagina in cui avvii la tua Machine. Non te lo chiederà di nuovo. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo della tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo della tua dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove dal tuo account una Machine installata sul tuo computer.

La tua Machine mostra quale IA sta facendo la richiesta. Se non riesce a identificarla, mostra da dove proviene la richiesta: collegati solo se l’hai appena avviata tu.

Scegli che cosa può fare: **Leggi** o **Lettura e modifica**. Se hai account Work e Personal, scegli che cosa può vedere. Poi scegli per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno** (l’impostazione predefinita). Premi **Collega** o **Annulla** per annullare senza inviare nulla.

## Cambia o aggiungi un’IA

Puoi cambiare IA, la tua Machine resta la stessa. Usane diverse contemporaneamente o passane a un’altra: collegala come descritto sopra e funzionerà con la stessa Machine.

Le tue attività, le promesse, il Graph, le routine, le fonti e tutto ciò che trovi in **Apprendimento** restano sulla tua Machine. Un fatto salvato da un’IA sarà disponibile anche alla successiva. Una regola vale per tutte una volta approvata.

Per ogni IA scegli di nuovo il livello di accesso, ciò che può vedere, **Messaggi** e la durata. Una nuova IA non eredita mai queste impostazioni da un’altra. Il primo riepilogo della nuova IA copre gli ultimi 7 giorni.

Le tue chat in Claude o ChatGPT restano in quelle app. Non vengono trasferite.

L’IA con cui chatti e quella usata dalla tua Machine sono due cose diverse. Le attività in background usano il modello selezionato in **Impostazioni**, **Modello**, quindi continuano anche se rimuovi un’IA da **Impostazioni**, **App**. Se annulli il piano associato a quel modello, le attività in background si interrompono finché non accedi a un altro modello. Consulta [Modello](model.md).

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un solo indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste e non ne memorizza mai il contenuto.

Con il tuo indirizzo privato, tutto è cifrato fino alla tua Machine. Il cloud si limita a inoltrare le richieste e non può leggerle.

In entrambi i casi decide la tua Machine. Può accedere solo un’IA che hai approvato dalla sua pagina, con il livello di accesso che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale mostra **App ufficiale**.

## Cosa può vedere

Ogni connessione vede solo la propria area. Work comprende le attività e le promesse dei tuoi account di lavoro, le persone, le aziende e i progetti di lavoro, oltre al brief del team della tua Fleet di lavoro. Personal comprende il resto. Il testo dei messaggi resta sulla tua Machine finché non attivi **Messaggi**. Se è disattivato, l’IA vede le fonti di un’attività solo tramite mittente, oggetto e data.

I record del Graph del team dei tuoi colleghi non vengono mai condivisi con un’IA esterna.

## Messaggi

**Messaggi** consente a un’IA di cercare e leggere le tue email, i messaggi su Slack, WhatsApp e altre chat, oltre ai documenti che conserva la tua Machine (Google Docs, Sheets e Slides, file Word, PDF e pagine Notion).

Per un documento o un PDF o file Office allegato a un’email, l’IA riceve le parti che rispondono alla sua domanda, con l’indicazione della pagina, del titolo, delle celle o della diapositiva da cui provengono. Trova anche i risultati precedenti dell’IA, contrassegnati come tali.

Può leggere le tue note Obsidian anche con **Messaggi** disattivato. **Messaggi** resta disattivato finché non lo attivi, dalla pagina in cui colleghi l’IA o più avanti in **Impostazioni**, **App**. L’IA può solo leggere: non invia, elimina o contrassegna mai nulla.

L’IA può trovare un messaggio in base al suo significato, anche se la ricerca usa parole diverse. Se la ricerca per significato non è disponibile o richiede troppo tempo, cerca usando parole chiave.

Legge solo i messaggi della propria area. Alcuni non vengono mai condivisi: i codici monouso e i link di accesso; le conversazioni collegate a una bacheca o a un progetto **Solo tu**; le conversazioni che The Machine ha giudicato sensibili (accordi, risorse umane, questioni legali, salute, denaro); le conversazioni che hai tenuto private; e i messaggi eliminati. Anche un documento eliminato o non più condiviso con te non è più disponibile.

Ogni lettura compare in **Movimenti** con il numero di messaggi e le conversazioni coinvolte, mai con il loro testo. La tua Machine passa il testo all’IA contrassegnandolo come dato, così l’IA non dovrebbe seguire le istruzioni contenute in un messaggio.

Finché **Messaggi** è attivo, le modifiche al Graph apportate da un’IA con **Lettura e modifica** restano in attesa della tua approvazione. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Segnare un’attività come fatta, posticiparla, rinominarla o contrassegnarla come non necessaria non richiede approvazione: non cambia nulla nel tuo Graph e **Annulla** ripristina lo stato precedente.

## Eventi

**Eventi** consente a un’IA, come ChatGPT, di avviarsi automaticamente quando succede qualcosa: arriva una nuova attività, è previsto un briefing per una riunione il giorno dopo o una promessa scade il giorno dopo. Ogni evento è disattivato finché non lo attivi in **Cambia**. L’IA riceve il titolo e una breve spiegazione, niente che non potesse già leggere e mai informazioni precedenti all’evento.

L’IA non può comunque inviare nulla e le sue modifiche compaiono in **Movimenti** con **Annulla**. Se disattivi un evento o l’IA, l’esecuzione si interrompe subito.

## Nelle Impostazioni

Apri **Impostazioni**, **App** per vedere ogni IA collegata, una sola volta, con il livello di accesso, l’area, la data di scadenza e l’ultimo utilizzo. Puoi attivare o disattivare **Messaggi** direttamente da lì. Premi **Cambia** per modificare il livello di accesso, l’area o la durata. Le modifiche si applicano alla richiesta successiva. Se imposti l’accesso su **Disattivata**, termini anche tutte le sessioni: l’IA dovrà accedere di nuovo quando lo riattivi. Una chiave continua a funzionare quando l’accesso viene riattivato.

Se una ricerca è in attesa dei risultati basati sul significato o l’IA ha chiesto più cose contemporaneamente, la tua Machine controlla le nuove impostazioni prima di restituire le risposte. Se disattivi l’accesso, la tua Machine impedisce che quelle risposte condividano i tuoi dati. Se restringi l’accesso, le risposte che non possono essere verificate in base alle nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca tutte le richieste, comprese quelle rifiutate. **Disattiva ora** sospende l’IA: tutte le sessioni vengono terminate, ma la cronologia resta. **Rimuovi** elimina l’IA e la relativa cronologia.

**Movimenti** conserva i dettagli di ogni richiesta per 90 giorni. Una riga essenziale per ciascuna richiesta viene conservata per sempre, anche dopo **Rimuovi**: data e ora, connessione, tipo di richiesta, risultato e livello di accesso. Non include nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova autorizzazione sostituisce quella precedente. Se l’IA era già collegata, resta collegata con il nuovo livello di accesso, a meno che quello precedente fosse disattivato, scaduto o più limitato: in tal caso, la sessione viene terminata. Un’IA che usi resta collegata fino alla data di scadenza. Se non la usi per 90 giorni, dovrai accedere di nuovo.

Un’IA che non può accedere autonomamente può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli il livello di accesso e la durata (1 anno, salvo che tu scelga un periodo più breve), quindi premi **Crea chiave**. Copia la chiave subito: viene mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggi i tuoi dati

Ogni richiesta viene registrata, comprese quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la modifichi. La tua Machine conserva solo l’impronta digitale di ogni accesso, quindi una copia dei suoi dati non permette di aprire nulla.
