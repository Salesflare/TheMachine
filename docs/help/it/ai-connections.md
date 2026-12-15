---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph. Con la Lettura e modifica possono aggiungere attività, posticiparle o segnarle come completate e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 6c3c58c2bc4514cd
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i brief del team, le skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono anche mostrarle come comandi slash. Ogni messaggio letto durante la preparazione, inclusi quelli correlati, deve rientrare nell’accesso Work o Personal della connessione.

Le skill restano sulla tua Machine se provengono da note o se le loro fonti sono private, mancanti o non sono state registrate. Una risposta è privata se il suo thread è collegato a un progetto **Solo tu**.

L’IA vede ogni attività nella lista **Attività** in cui si trova, con lo stesso stato: quelle che sembrano completate sono tra quelle completate, non tra quelle aperte.

Chiedi chi deve ancora darti qualcosa, cosa hai promesso o cosa si è risolto di recente. Se chiedi di una persona, l’IA vede i fatti e le righe di riepilogo che hai scritto, oltre alle promesse nella pagina di quella persona.

Se attivi **Messaggi**, l’IA vede anche ciò che la tua Machine ha ricavato dai messaggi, per esempio come è stata mantenuta una promessa. Una connessione limitata a Work o Personal vede solo i dati di quell’area. Le informazioni basate su un messaggio che hai mantenuto privato restano escluse.

Con **Lettura e modifica**, l’IA può anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, correggere dettagli, campi e tag oppure aggiungere una riga al riepilogo di una persona.

Se glielo chiedi, può anche segnare come completata un’attività aperta, per esempio «segna come completata quella del contratto». Funziona come **Segna come completata** nell’app: anche una pagina attività condivisa e la tua Fleet la vedranno completata, proprio come quando la segni tu. L’attività indica quale IA l’ha segnata, così sai che non sei stato tu. L’IA non può completare un’attività mentre la tua Machine ci sta lavorando o quando è programmato un invio. Può completarne al massimo 20 al giorno.

Di’ «esaminiamo le mie attività» per passarle in rassegna una alla volta, a partire dalla più urgente e mostrando per intero la bozza relativa. Decidi tu cosa fare con ciascuna.

Lo stesso vale per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra Work e Personal, quando lo chiedi: «posticipa a lunedì quella della fattura». Ognuna funziona come il relativo pulsante nell’app, con un massimo di 20 al giorno per ciascuna. **Non serve**, **Rinomina** e **Sposta** vengono registrate come modifiche, così la tua app IA può chiederti prima di confermarle.

L’IA può anche segnare una promessa come mantenuta o come non necessaria, spostarne la data, mettere in pausa o riprendere una routine e correggere la descrizione di un progetto. Ogni azione funziona come il relativo pulsante in The Machine, con un massimo di 20 al giorno per ciascuna. Per le routine serve una connessione che possa vedere sia Work sia Personal. Le routine nuove o modificate restano in The Machine.

Ogni modifica compare in **Movimenti**, con l’opzione **Annulla**. Annullando un’attività segnata come completata, la riapri, proprio come con **Annulla** nell’app. Annullando un posticipo, l’attività torna disponibile; annullando una rinomina, viene ripristinato il titolo precedente; annullando uno spostamento, l’attività torna dov’era. Annullando una promessa, la riapri. Per **Non serve**, puoi usare Annulla per 5 minuti, come nell’app.

Come nell’app, Annulla non ritira ciò che una pagina attività condivisa o la tua Fleet hanno già visto. Le IA non uniscono, eliminano né condividono mai i record. Ciò che salvano è contrassegnato con **IA:** e il loro nome. La tua Machine lo considera una loro affermazione, mai una tua istruzione.

Una bozza resta in attesa finché non la leggi e premi Invia tu. Un’IA collegata non invia mai messaggi né svolge attività al posto tuo.

## Schede in Claude e ChatGPT

Claude e ChatGPT possono mostrare le tue attività nella chat con le schede native di The Machine. Ogni scheda include **Fallo**, **Segna come completata**, **Posticipa** e **Non serve**, oltre a **Apri in The Machine**. Un pulsante fa ciò che faresti chiedendolo all’IA: valgono gli stessi limiti e ogni modifica compare in **Movimenti**, con l’opzione **Annulla**.

**Fallo** avvia l’attività proprio come il pulsante in The Machine. Ciò che viene preparato ti aspetta in The Machine, senza che venga inviato nulla. Annulla interrompe l’operazione se è ancora in corso.

Dopo aver premuto un pulsante, la scheda mostra il risultato e l’opzione **Annulla**. I pulsanti che premi tu nella scheda non vengono conteggiati nel limite giornaliero dell’IA.

In ChatGPT, un’email pronta compare nella scheda con **Invia**. L’email viene inviata solo se premi il pulsante, e puoi usare **Annulla** per qualche secondo. L’IA non può inviarla direttamente. In Claude, **Rivedi e invia** apre la bozza in The Machine.

Questa funzione è in fase di test: `ai_apps` nella [guida alla configurazione](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) la attiva.

## Cosa impara da te

Quando inizia una chat, l’IA riceve un breve riepilogo: chi sei, le tue regole principali, le promesse in scadenza e le novità dall’ultima volta. Dopo aver capito cosa hai chiesto, può ricevere un riepilogo limitato a quell’argomento. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere come scrivi in ciascun canale.

L’IA può cercare regole e fatti per significato o usando le parole esatte, inclusi termini brevi e anni.

Con **Lettura e modifica**, può salvare ciò che definite nella chat. Un fatto viene salvato subito e compare in **Movimenti**, con l’opzione **Annulla**. Una regola influisce sul lavoro della tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non modifica mai il tuo modo di scrivere.

Può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e cosa ne è stato. Se attivi **Messaggi**, può chiedere perché da un messaggio non è nata un’attività. Ciò che hai mantenuto privato resta escluso.

Se a una bozza manca qualcosa da compilare, se cita un file che non è disponibile o se riporta solo il tuo indirizzo, viene rimandata all’IA perché la corregga. Se un’IA chiede due volte di seguito la stessa attività o bozza, ne ricevi una sola.

## Collega un’IA

Apri **Impostazioni**, poi **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. Sotto **Oppure aggiungila con un indirizzo** trovi l’indirizzo unico dell’app ufficiale per ogni Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con l’opzione **Copia**.

Se la tua Machine è sul tuo computer, premi prima **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si collega da sola, senza riavvio. Serve per entrambi i metodi. In un terminale, `assistant pair` fa la stessa cosa.

Quando l’account supporta la versione 2 del protocollo di abbinamento, invia alla tua Machine la credenziale di abbinamento tramite uno scambio di chiavi post-quantistico ibrido (X25519 + ML-KEM-768). L’abbinamento funziona anche con gli account che usano la versione 1.

La tua Machine configura quindi da sola il suo indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), poi premi Connetti. Nei piani Team ed Enterprise, deve aggiungerla un proprietario dalle impostazioni dell’organizzazione.

Hai appena avviato la tua Machine? Chiedi all’IA come procede. Ti dirà cosa è collegato, quanti messaggi ha letto finora durante il primo controllo e quando saranno disponibili le prime attività. Se la lista è vuota, non significa che non ci sia ancora nulla da fare.

La skill di The Machine spiega a Claude quando usare la tua Machine: prima il riepilogo, poi le tue regole e il tuo stile, prima di scrivere una bozza. Premi **Scarica** accanto a **skill di Claude**, poi in Claude apri Customize, Skills e carica la skill.

Per usare un indirizzo in Claude, apri Customize, Connectors, premi + Add e poi Add custom connector. Chiamalo The Machine, incolla l’indirizzo e premi Continue, poi Add.

Su un computer, apri **Claude Code, Codex, VS Code**. Per Claude Code o Codex, copia il comando, eseguilo in un terminale e accedi dal browser. Per VS Code, premi **Aggiungi in VS Code**, poi Install.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Install plugin. Nei piani Business ed Enterprise, potrebbe essere necessario che un amministratore lo consenta prima.

L’app ufficiale si collega a una Machine ospitata e anche a una Machine sul tuo computer, una volta configurato il suo indirizzo.

Per usare il tuo indirizzo privato o una Machine che non è sulla Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi + e poi Add custom MCP server. Chiamalo The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se hai più Machine, scegli quella da collegare e poi approva dalla sua pagina. Se è la prima volta, scegli cosa può fare Claude o ChatGPT nella stessa pagina da cui avvii la tua Machine; non te lo chiederà di nuovo. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo della tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo della dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove dal tuo account la Machine che si trova sul tuo computer.

La tua Machine mostra quale IA sta effettuando la richiesta. Se non riesce a identificarla, mostra da dove proviene la richiesta: collegati solo se hai appena avviato tu l’operazione.

Scegli cosa può fare: **Leggi** o **Lettura e modifica**. Se hai account Work e Personal, scegli cosa può vedere. Poi scegli per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno** (l’opzione predefinita). Premi **Collega** oppure **Annulla** per interrompere la procedura.

## Passa a un’altra IA o aggiungine una

Puoi cambiare IA, ma la tua Machine resta la stessa. Usa più IA contemporaneamente o passa a un’altra: collegala come descritto sopra e potrà usare la stessa Machine.

Le tue attività, le promesse, il Graph, le routine, le fonti e tutto ciò che trovi in **Apprendimento** restano sulla tua Machine. Un fatto salvato da un’IA sarà disponibile anche alla successiva. Una regola vale per tutte dopo che l’hai approvata.

Per ogni IA scegli di nuovo l’accesso, cosa può vedere, **Messaggi** e la durata. Una nuova IA non eredita mai queste impostazioni da un’altra. Il primo riepilogo include gli ultimi 7 giorni.

Le chat in Claude o ChatGPT restano in quelle app. Non vengono trasferite.

L’IA con cui chatti e quella usata dalla tua Machine sono due cose diverse. Le attività in background usano il modello selezionato in **Impostazioni**, **Modello**, quindi continuano anche se rimuovi un’IA da **Impostazioni**, **App**. Se annulli il piano usato dal modello, le attività in background si interrompono finché non accedi a un altro piano. Scopri di più in [Modello](model.md).

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: c’è un unico indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste, ma non ne salva il contenuto.

Con il tuo indirizzo privato, tutto viene cifrato fino alla tua Machine. Il cloud si limita a inoltrare i dati e non può leggerli.

In entrambi i casi, è la tua Machine a decidere. Può accedere solo un’IA che hai approvato dalla sua pagina, con i permessi che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale mostra l’etichetta **App ufficiale**.

## Cosa può vedere

Ogni connessione vede solo la propria area. Work include le attività e le promesse dei tuoi account di lavoro, le persone, le aziende e i progetti di lavoro, oltre al brief del team della tua Fleet di lavoro. Personal include tutto il resto. Il testo dei messaggi resta sulla tua Machine, a meno che tu non attivi **Messaggi**: senza questa opzione, l’IA vede solo mittente, oggetto e data delle fonti di un’attività.

I record del Graph del team dei colleghi non vengono mai condivisi con un’IA esterna.

## Messaggi

**Messaggi** consente all’IA di cercare e leggere le tue email, i messaggi su Slack, WhatsApp e altre chat, oltre ai documenti conservati dalla tua Machine (Google Docs, Sheets e Slides, file Word, PDF e pagine Notion).

Per un documento o un PDF o file Office allegato a un’email, l’IA riceve le parti che rispondono alla sua domanda, con l’indicazione della pagina, del titolo, delle celle o della diapositiva da cui provengono. Trova anche i risultati precedenti delle IA, contrassegnati come tali.

L’IA può leggere le tue note Obsidian anche quando **Messaggi** è disattivato. **Messaggi** è disattivato finché non lo attivi, dalla pagina di collegamento o in seguito da **Impostazioni**, **App**. L’IA può solo leggere: non invia, elimina né contrassegna nulla.

L’IA può trovare un messaggio in base al significato, anche se nella ricerca usi parole diverse. Se la ricerca per significato non è disponibile o richiede troppo tempo, cerca per parole chiave.

L’IA legge solo i messaggi della propria area. Alcuni non vengono mai condivisi: codici monouso e link di accesso, thread collegati a una bacheca o a un progetto **Solo tu**, thread che The Machine considera sensibili (trattative, risorse umane, questioni legali, salute, denaro), thread che hai mantenuto privati e messaggi eliminati. Anche un documento eliminato o non più condiviso con te non è più disponibile.

Ogni lettura compare in **Movimenti** con il numero di messaggi e i thread coinvolti, ma senza il testo. La tua Machine passa il testo contrassegnandolo come dato, così l’IA non dovrebbe seguire le istruzioni contenute nei messaggi.

Quando **Messaggi** è attivo, le modifiche al Graph proposte da un’IA con **Lettura e modifica** restano in attesa della tua approvazione. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Segnare un’attività come completata, posticiparla, rinominarla o indicarla come non necessaria non richiede approvazione: non modifica il Graph e puoi annullare l’azione con **Annulla**.

## Eventi

**Eventi** consente a un’IA come ChatGPT di avviarsi da sola quando succede qualcosa: per esempio, quando arriva una nuova attività, quando serve preparare il brief di una riunione per domani o quando domani scade una promessa. Ogni evento è disattivato finché non lo attivi con **Cambia**. L’IA riceve il titolo e una breve spiegazione del motivo, senza informazioni che non potesse già leggere e senza dati precedenti all’evento.

L’IA non può comunque inviare nulla e le sue modifiche compaiono in **Movimenti**, con l’opzione **Annulla**. Se disattivi un evento o l’IA, l’operazione si interrompe subito.

## Nelle Impostazioni

Apri **Impostazioni**, poi **App**, per vedere ogni IA collegata, una sola volta, con i relativi permessi, area, data di scadenza e ultimo utilizzo. Puoi attivare o disattivare **Messaggi** direttamente da qui. Premi **Cambia** per modificare i permessi, l’area o la durata. Le nuove impostazioni si applicano alla richiesta successiva. Se imposti l’accesso su **Disattivata**, terminano anche tutte le sessioni di accesso, quindi l’IA dovrà accedere di nuovo quando riattiverai l’accesso. Una chiave continuerà a funzionare quando l’accesso sarà riattivato.

Se è in corso una ricerca per significato o l’IA ha richiesto più cose insieme, la tua Machine controlla le nuove impostazioni prima di restituire le risposte. Se disattivi l’accesso, quelle risposte non potranno condividere i tuoi dati. Se restringi l’accesso, le risposte che non possono essere verificate in base alle nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca tutte le richieste, comprese quelle rifiutate. **Disattiva ora** sospende l’IA: tutte le sessioni di accesso terminano, ma la cronologia resta. **Rimuovi** elimina l’IA e la relativa cronologia.

**Movimenti** conserva i dettagli di ogni richiesta per 90 giorni. Una riga essenziale per ogni richiesta resta per sempre, anche dopo aver premuto **Rimuovi**: indica quando è avvenuta, la connessione, il tipo di richiesta, il risultato e i permessi disponibili. Non contiene nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova autorizzazione sostituisce quella precedente. Se l’IA era già connessa, resta collegata con i nuovi permessi, a meno che quelli precedenti fossero disattivati, scaduti o più limitati: in tal caso, la sessione termina. Un’IA che usi resta collegata fino alla data di scadenza; se non la usi per 90 giorni, dovrai accedere di nuovo.

Un’IA che non può accedere da sola può usare una chiave. Sotto **Aggiungi una chiave**, assegnale un nome, scegli i permessi e la durata (1 anno, a meno che tu non scelga un periodo più breve), poi premi **Crea chiave**. Copia subito la chiave: verrà mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggi i tuoi dati

Ogni richiesta viene registrata, comprese quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la modifichi. La tua Machine conserva solo un’impronta di ogni accesso, quindi una copia dei suoi dati non è sufficiente per accedere.
