---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph. Con Lettura e modifica possono anche aggiungere attività, posticiparle, segnarle come completate e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 2ad296f9dfe735eb
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i briefing del team, le skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono anche mostrarle come comandi slash. Ogni messaggio letto durante la preparazione, compresi quelli correlati, deve rientrare nell’accesso Work o Personal della connessione.

Le skill restano sulla tua Machine se provengono da note o se le loro fonti sono private, mancanti o non registrate. Una risposta è privata se la sua conversazione è collegata a un progetto **Solo tu**.

L’IA vede ogni attività nella lista **Attività** in cui compare, con lo stesso stato: quelle completate compaiono insieme alle altre completate, non tra quelle aperte.

Chiedi chi deve ancora darti qualcosa, che cosa hai promesso o che cosa è stato risolto di recente. Chiedi informazioni su una persona: l’IA vede i fatti e le righe di riepilogo che hai scritto, oltre alle promesse nella pagina di quella persona.

Se attivi **Messaggi**, l’IA vede anche ciò che la tua Machine ha ricavato dai messaggi, per esempio come è stata mantenuta una promessa. Una connessione limitata a Work o Personal vede solo quella parte. Non può vedere le informazioni basate su messaggi che hai tenuto privati.

Con **Lettura e modifica**, l’IA può anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, aggiungere una persona o un’azienda, correggere dettagli, campi e tag oppure aggiungere una riga al riepilogo di una persona.

Se glielo chiedi, può anche segnare come completata un’attività aperta, per esempio: «segna come completata quella del contratto». Funziona come **Segna come completata** nell’app: anche una pagina attività condivisa e la tua Fleet la vedranno come completata, proprio come quando la completi tu. L’attività indica quale IA l’ha completata, così sai che non sei stata tu. L’IA non può completare un’attività mentre la tua Machine ci sta lavorando o quando è programmato un invio. Può completarne al massimo 20 al giorno.

Di’ «rivediamo le mie attività» per esaminarle una alla volta, iniziando dalla più urgente e mostrando la bozza per intero. Decidi tu che cosa fare con ciascuna.

Lo stesso vale per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra Work e Personal, quando lo chiedi, per esempio: «posticipa quella della fattura a lunedì». Ognuna di queste azioni funziona come il relativo pulsante nell’app e può essere usata al massimo 20 volte al giorno. Le azioni Non serve, Rinomina e Sposta vengono segnalate come modifiche, così la tua app IA può chiederti di confermarle prima.

L’IA può anche segnare una promessa come completata o non necessaria, spostarne la data, mettere in pausa o riprendere una routine e correggere la descrizione di un progetto. Ognuna di queste azioni funziona come il relativo pulsante in The Machine e può essere usata al massimo 20 volte al giorno. Per le routine serve una connessione che possa vedere sia Work sia Personal. Le routine nuove o modificate restano in The Machine.

Ogni modifica compare in **Movimenti** con **Annulla**. Annullare un’attività completata la riapre, come fa **Annulla** nell’app. Annullare un posticipo ripristina l’attività, annullare una rinomina ripristina il titolo precedente e annullare uno spostamento la riporta dov’era. Annullare una promessa la riapre. Per Non serve, puoi annullare l’azione per 5 minuti, come nell’app.

Come nell’app, Annulla non può ritirare ciò che una pagina attività condivisa o la tua Fleet ha già visto. L’IA non unisce, elimina né condivide mai i record. Ciò che salva viene contrassegnato con **IA:** e il suo nome. La tua Machine lo considera un’informazione fornita dall’IA, mai un’istruzione.

Una bozza resta in attesa finché non la leggi e premi Invia tu. Un’IA collegata non invia mai un messaggio e non svolge mai un’attività al posto tuo.

## Schede in Claude e ChatGPT

Claude e ChatGPT possono mostrare le tue attività nella chat sotto forma di schede di The Machine, con **Fallo**, **Segna come completata**, **Posticipa** e **Non serve** su ciascuna, oltre a **Apri in The Machine**. Un pulsante fa ciò che fa una richiesta all’IA: valgono gli stessi limiti e ogni modifica compare in **Movimenti** con **Annulla**.

**Fallo** avvia l’attività come fa il pulsante in The Machine. Ciò che viene preparato ti aspetta in The Machine: non viene inviato nulla. Puoi annullare l’azione per interromperla mentre è ancora in corso.

Su una bozza di email pronta, **Chiedi modifiche** (sotto Altro) propone modifiche rapide. In alternativa, puoi dire nella chat che cosa vuoi cambiare. The Machine riscrive solo il testo della bozza e ti mostra la nuova versione. Mantiene i destinatari e gli allegati, e devi comunque premere Invia tu. Annulla ripristina la bozza precedente.

Dopo che premi un pulsante, la scheda mostra l’esito e **Annulla** è subito disponibile. Le azioni che esegui tu sulla scheda non rientrano nel limite giornaliero dell’IA.

In ChatGPT, una bozza di email pronta compare nella scheda con **Invia**. L’email viene inviata solo quando premi il pulsante. Hai qualche secondo per **Annulla**. L’IA non può inviare email. In Claude, **Rivedi e invia** apre la bozza in The Machine.

Questa funzione è in fase di test: `ai_apps` nella [guida alla configurazione](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) la attiva.

## Cosa impara da te

Quando inizia una chat, l’IA riceve un breve briefing: chi sei, le tue regole principali, le promesse in scadenza e le novità dall’ultima volta. Quando sa che cosa hai chiesto, può ricevere un briefing limitato a quell’argomento. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere come scrivi in ogni canale. Se attivi **Messaggi**, può anche esaminare ciò che hai scritto di recente a una persona, così la bozza che le invia rispecchia il tuo stile.

L’IA può cercare regole e fatti in base al significato o alle parole esatte, compresi termini brevi e anni.

Con **Lettura e modifica**, l’IA può salvare ciò che decidi durante la chat. Un fatto viene salvato subito e puoi annullarlo da **Movimenti**. Una regola influisce sul lavoro che svolge la tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non modifica mai il tuo stile di scrittura.

L’IA può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e che cosa ne è stato. Se attivi **Messaggi**, può chiedere perché da un messaggio non è nata un’attività. Ciò che hai tenuto privato resta escluso.

Una bozza con un campo ancora da compilare, un file menzionato ma non disponibile o solo il tuo indirizzo come destinatario viene rimandata all’IA perché la corregga. Se un’IA richiede la stessa attività o bozza due volte di seguito, ne ricevi una sola.

## Collega un’IA

Apri **Impostazioni**, poi **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. Sotto **Oppure aggiungila con un indirizzo** trovi l’indirizzo unico dell’app ufficiale per tutte le Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con **Copia**.

Su una Machine installata sul tuo computer, premi prima **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina da sola, senza bisogno di riavviarla. Serve per entrambi i metodi. In un terminale, `assistant pair` fa la stessa cosa.

Se l’account supporta la versione 2 del protocollo di abbinamento, invia alla tua Machine le credenziali di abbinamento usando uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768). L’abbinamento funziona anche con gli account che usano la versione 1.

La tua Machine configura poi da sola il suo indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), poi premi Connect. Con i piani Team ed Enterprise, l’aggiunta deve essere effettuata da un proprietario nelle impostazioni dell’organizzazione.

Hai appena avviato la tua Machine? Chiedi all’IA come procede. Ti dirà che cosa è collegato, quanti messaggi ha letto finora durante la prima analisi e quando dovrebbero comparire le prime attività. Se all’inizio la lista è vuota, non significa che non ci sia ancora nulla da fare.

Se la posta o il calendario non sono ancora collegati, l’IA lo sa e sa dove collegarli in **Connessioni**. Te lo ricorda al massimo una volta per conversazione. Quando entrambi sono collegati, oppure quando completi quel passaggio dalla dashboard, smette di ricordartelo.

La skill di The Machine indica a Claude quando usare la tua Machine: prima il briefing, poi le tue regole e il tuo stile, prima di preparare qualsiasi bozza. Premi **Scarica** accanto a **skill di Claude**. Poi, in Claude, apri Customize, Skills e carica la skill.

Per usare un indirizzo in Claude, apri Customize, Connectors, premi + Add e poi Add custom connector. Chiamalo The Machine, incolla l’indirizzo, premi Continue e poi Add.

Su un computer, apri **Claude Code, Codex, VS Code**. Per Claude Code o Codex, copia il comando, eseguilo in un terminale e accedi dal browser. Per VS Code, premi **Aggiungi in VS Code**, poi seleziona Install.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Install plugin. Con i piani Business ed Enterprise, potrebbe essere necessario che un amministratore lo autorizzi prima.

L’app ufficiale si collega a una Machine ospitata e, una volta configurato il suo indirizzo, anche a una Machine installata sul tuo computer.

Per usare il tuo indirizzo privato o una Machine che non fa parte di Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi + e poi Add custom MCP server. Chiamalo The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se hai più Machine, scegli questa e approva la richiesta dalla pagina della tua Machine. È la prima volta che la usi? Scegli che cosa Claude o ChatGPT può fare nella stessa pagina in cui avvii la tua Machine. Non ti verrà chiesto di nuovo. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo nella tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo della dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove dal tuo account una Machine installata sul tuo computer.

Su una Machine installata sul tuo computer, quando approvi un’IA si apre la pagina della dashboard. Perciò il browser deve essere collegato alla rete Tailscale. Per approvare da qualsiasi browser, esegui `assistant passkey` sul computer su cui è installata la tua Machine e aggiungi una passkey. Poi, per **Collega**, ti verrà chiesta la passkey. `assistant passkey reset` la rimuove; le IA collegate restano collegate. Non è ancora stato testato su Mac o Windows.

La tua Machine mostra quale IA sta inviando la richiesta. Se non riesce a identificarla, mostra da dove proviene la richiesta: collegala solo se hai appena avviato tu la procedura.

Scegli che cosa può fare: **Leggi** o **Lettura e modifica**. Se hai sia un account Work sia uno Personal, scegli che cosa può vedere; altrimenti vede entrambi. Poi scegli la durata: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno** (l’opzione predefinita). Premi **Collega** oppure **Annulla** per rifiutare la richiesta.

## Passa a un’altra IA o aggiungine una

Puoi cambiare IA, ma la tua Machine resta la stessa. Usa più IA contemporaneamente oppure passa a un’altra: collegala come descritto sopra e potrà usare la stessa Machine.

Le tue attività, le promesse, il Graph, le routine, le fonti e tutto ciò che è in **Apprendimento** restano sulla tua Machine. Un fatto salvato da un’IA sarà disponibile anche per la successiva. Una regola vale per tutte le IA dopo che l’hai approvata.

Per ogni IA scegli di nuovo il livello di accesso, ciò che può vedere, **Messaggi** e la durata. Una nuova IA non eredita mai queste impostazioni da un’altra. Il suo primo briefing include gli ultimi 7 giorni.

Le chat in Claude o ChatGPT restano nell’app. Non vengono trasferite.

L’IA con cui chatti e quella usata dalla tua Machine sono due cose diverse. Le attività in background usano il modello selezionato in **Impostazioni**, **Modello**, quindi continuano anche se rimuovi un’IA da **Impostazioni**, **App**. Se annulli il piano del modello, le attività in background si interrompono finché non accedi a un altro. Consulta [Modello](model.md).

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un unico indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste e non ne conserva mai il contenuto.

Con il tuo indirizzo privato, tutto è crittografato fino alla tua Machine. Il cloud si limita a inoltrare le richieste e non può leggerle.

In entrambi i casi, decide la tua Machine. Può accedere solo un’IA che hai approvato dalla relativa pagina, con il livello di accesso che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale mostra **App ufficiale**.

## Che cosa può vedere

Una connessione vede solo la propria area. Work comprende le attività e le promesse degli account di lavoro, le persone, le aziende e i progetti di lavoro, oltre al briefing del team della tua Fleet di lavoro. Personal comprende tutto il resto. Il testo dei messaggi resta sulla tua Machine, a meno che non attivi **Messaggi**: senza questa opzione, l’IA vede solo il mittente, l’oggetto e la data delle fonti di un’attività.

I record del Graph del team dei tuoi colleghi non vengono mai condivisi con un’IA esterna.

## Messaggi

**Messaggi** consente a un’IA di cercare e leggere le tue email, chat di Slack, WhatsApp e altre app, gli appunti delle riunioni e i documenti che la tua Machine conserva (Google Docs, Sheets e Slides, file Word, PDF e pagine Notion).

Per un documento o un PDF o file di Office allegato a un’email, l’IA riceve le parti che rispondono alla sua domanda, insieme alla pagina, all’intestazione, alle celle o alla diapositiva da cui provengono. Trova anche i risultati precedenti delle IA, contrassegnati come tali.

Può leggere le tue note di Obsidian anche con Messaggi disattivato. Messaggi è disattivato finché non lo attivi, dalla pagina in cui colleghi l’IA o più tardi in **Impostazioni**, **App**. L’IA può solo leggere: non invia, elimina o contrassegna nulla.

L’IA può trovare un messaggio in base al suo significato, anche se la ricerca usa parole diverse. Cerca per parole chiave quando la ricerca per significato non è disponibile o richiede troppo tempo.

Gli appunti delle riunioni comprendono quelli che hai aggiunto a una riunione, quelli scritti da The Machine e quelli provenienti da Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Tutto ciò che inserisci sotto **Note** viene considerato un appunto. Le trascrizioni non vengono mai condivise, né gli appunti di una riunione che l’IA non può vedere.

L’IA legge solo i messaggi della propria area. Alcuni non vengono mai condivisi: i codici monouso e i link di accesso, le conversazioni collegate a una bacheca o a un progetto **Solo tu**, le conversazioni che The Machine ha classificato come sensibili (trattative, risorse umane, questioni legali, salute, denaro), quelle che hai tenuto private e i messaggi eliminati. Anche un documento eliminato o non più condiviso con te non è accessibile.

Ogni lettura compare in **Movimenti**, con il numero di messaggi e le conversazioni interessate, ma senza il testo. La tua Machine passa il testo all’IA contrassegnandolo come dato, così l’IA non dovrebbe seguire le istruzioni contenute in un messaggio.

Quando Messaggi è attivo, le modifiche al Graph proposte da un’IA con **Lettura e modifica** restano in attesa della tua approvazione. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Completare, posticipare, rinominare o contrassegnare un’attività come non necessaria non richiede approvazione: non modifica nulla nel Graph e **Annulla** ripristina l’azione.

## Eventi

**Eventi** consente a un’IA come ChatGPT di avviarsi automaticamente quando succede qualcosa: viene creata una nuova attività, c’è un briefing per una riunione di domani o una promessa è in scadenza domani. Ogni evento è disattivato finché non lo attivi da **Cambia**. In seguito, l’IA riceve il titolo e una breve spiegazione del motivo, senza accedere a informazioni che non potrebbe già leggere né a contenuti precedenti all’evento.

L’IA non può comunque inviare nulla e le sue modifiche compaiono in **Movimenti** con **Annulla**. Se disattivi un evento o l’IA, l’attività si interrompe subito.

## In Impostazioni

Apri **Impostazioni**, poi **App**, per vedere una volta ciascuna IA collegata, con il relativo livello di accesso, l’area, la data di scadenza e l’ultimo utilizzo. Puoi attivare o disattivare **Messaggi** da qui. Premi **Cambia** per modificare il livello di accesso, l’area o la durata. Le nuove impostazioni valgono dalla chiamata successiva. Anche l’accesso **Disattivata** termina tutte le sessioni: dopo averlo riattivato, l’IA deve accedere di nuovo. Una chiave continua a funzionare una volta riattivata.

Se una ricerca è in attesa dei risultati basati sul significato o l’IA ha richiesto più cose contemporaneamente, la tua Machine controlla le nuove impostazioni prima di restituire le risposte. Disattivando l’accesso impedisci che le risposte condividano i tuoi dati. Se restringi l’accesso, le risposte che non possono essere verificate con le nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca tutte le chiamate, comprese quelle rifiutate. **Disattiva ora** sospende l’accesso: tutte le sessioni terminano, ma la cronologia resta. **Rimuovi** elimina l’IA e la sua cronologia.

**Movimenti** conserva i dettagli di ogni chiamata per 90 giorni. Una riga essenziale per ogni chiamata resta per sempre, anche dopo **Rimuovi**: quando è avvenuta, quale connessione è stata usata, il tipo di chiamata, l’esito e il livello di accesso. Non contiene nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova autorizzazione sostituisce quella precedente. Se l’IA aveva già effettuato l’accesso, resta collegata con il nuovo livello di accesso, a meno che l’autorizzazione precedente fosse disattivata, scaduta o consentisse meno: in tal caso, la sessione termina. Un’IA che usi resta collegata fino alla data di scadenza; se non la usi per 90 giorni, ti chiederà di accedere di nuovo.

Un’IA che non può accedere da sola può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli il livello di accesso e la durata (1 anno, a meno che tu non ne scelga una più breve), poi premi **Crea chiave**. Copia subito la chiave: viene mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggi i tuoi dati

Ogni chiamata viene registrata, comprese quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la modifichi. La tua Machine conserva solo un’impronta digitale per ogni accesso, quindi una copia dei suoi dati non consente di accedere.
