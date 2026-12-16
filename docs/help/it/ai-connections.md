---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph e, con Lettura e modifica, di aggiungere attività, posticiparle o segnarle come completate e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 67d23bf627f3ad08
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i briefing del team, le skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono anche mostrarle come comandi slash. Tutti i messaggi letti durante la preparazione, compresi quelli correlati, devono rientrare nell’accesso Work o Personal della connessione.

Le skill restano sulla tua Machine se provengono da note o se le relative fonti sono private, mancanti o non registrate. Una risposta è privata se la sua conversazione è collegata a un progetto **Solo tu**.

L’IA vede ogni attività nella stessa sezione in cui appare nel tuo elenco **Attività**, con lo stesso stato: quelle completate sono tra quelle completate, non tra quelle aperte.

Chiedi chi ti deve ancora qualcosa, cosa hai promesso o cosa è stato risolto di recente. Chiedi informazioni su una persona e l’IA vedrà i fatti e le frasi di riepilogo che hai scritto, oltre alle promesse nella pagina di quella persona.

Con **Messaggi** attivo, vede anche ciò che la tua Machine ha scritto a partire dai tuoi messaggi, per esempio come è stata mantenuta una promessa. Una connessione con accesso solo a Work o Personal vede solo quella parte. Inoltre, non può vedere ciò che si basa su un messaggio che hai mantenuto privato.

Con **Lettura e modifica** può anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, aggiungere una persona o un’azienda, correggere dettagli, campi e tag oppure aggiungere una frase al riepilogo di una persona.

Se glielo chiedi, può anche segnare come completata un’attività aperta, per esempio «segna come completata quella del contratto». Funziona come **Mark done** nell’app: anche una pagina attività condivisa e la tua Fleet la vedranno come completata, proprio come quando la completi tu. L’attività indica quale IA l’ha completata, così sai che non sei stato tu. L’IA non può completare un’attività mentre la tua Machine ci sta lavorando o se è previsto un invio programmato. Può completarne al massimo 20 al giorno.

Di’ «esaminiamo le mie attività» per affrontarle una alla volta, a partire dalla più urgente, con la bozza completa. Decidi tu cosa fare con ciascuna.

Lo stesso vale per **Snooze**, **Non serve**, **Rinomina** e **Sposta** tra Work e Personal, quando lo chiedi: «posticipa a lunedì quella della fattura». Ognuna funziona come il relativo pulsante nell’app, fino a un massimo di 20 al giorno per ciascuna. Le azioni Non serve, Rinomina e Sposta sono segnate come modifiche, così l’app di IA può chiederti prima di confermarle.

L’IA può anche segnare una promessa come completata o non necessaria, spostarne la data, mettere in pausa o riprendere una routine e correggere la descrizione di un progetto. Ogni azione funziona come il relativo pulsante in The Machine, fino a un massimo di 20 al giorno per ciascuna. Per le routine serve una connessione con accesso sia a Work sia a Personal. Le routine nuove o modificate restano in The Machine.

Ogni modifica appare in **Movimenti** con **Annulla**. Annullare un’attività completata la riapre, proprio come fa **Annulla** nell’app. Annullare un posticipo ripristina l’attività, annullare una rinomina ripristina il titolo precedente e annullare uno spostamento la riporta dov’era. Annullare una promessa la riapre. Puoi annullare l’azione Non serve per 5 minuti, come nell’app.

Come nell’app, Annulla non può ritirare ciò che una pagina attività condivisa o la tua Fleet hanno già visto. L’IA non unisce, elimina né condivide mai record. Ciò che salva viene contrassegnato con **IA:** e il suo nome. La tua Machine lo considera un’affermazione dell’IA, mai un’istruzione da parte tua.

Una bozza resta in attesa finché non la leggi e premi tu Invia. Un’IA collegata non invia mai messaggi e non svolge mai il lavoro di un’attività al posto tuo.

## Schede in Claude e ChatGPT

Claude e ChatGPT possono mostrare le tue attività nella chat come schede di The Machine, con **Fallo**, **Mark done**, **Snooze** e **Non serve** su ciascuna, oltre a **Apri in The Machine**. Un pulsante fa ciò che faresti chiedendo all’IA: valgono gli stessi limiti e ogni modifica appare in **Movimenti** con **Annulla**.

Nell’elenco delle attività aperte nella chat, vengono prima quelle che The Machine ha indicato come urgenti. L’elenco breve mostra tutte le attività urgenti nei risultati. Premi **Tutti** per vedere le altre, poi usa l’opzione Show here dell’app di chat per tornare all’elenco breve.

**Fallo** avvia l’attività come farebbe il pulsante in The Machine. Ciò che viene preparato ti aspetta in The Machine: non viene inviato nulla. Annulla interrompe l’attività mentre è ancora in corso.

Per una bozza di email pronta, **Chiedi modifiche** (in Altro) propone modifiche rapide. Puoi anche dire nella chat cosa vuoi cambiare. The Machine riscrive solo il testo della bozza e ti mostra la nuova versione. Mantiene i destinatari e gli allegati, e sei sempre tu a premere Invia. Annulla ripristina la bozza precedente.

Dopo aver premuto un pulsante, la scheda mostra il risultato e **Annulla** è subito disponibile. I pulsanti che premi tu sulla scheda non contano ai fini del limite giornaliero dell’IA.

In ChatGPT, una bozza di email pronta appare nella scheda con **Invia**. Viene inviata solo quando premi il pulsante, con qualche secondo per **Annulla**. L’IA non può inviarla. In Claude, **Rivedi e invia** apre la bozza in The Machine.

Questa funzionalità è in prova: `ai_apps` nella [guida alla configurazione](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) la attiva.

## Cosa impara da te

Quando inizia una chat, l’IA riceve un breve riepilogo: chi sei, le tue regole principali, le promesse in scadenza e cosa è cambiato dall’ultima volta. Quando sa cosa hai chiesto, può ricevere un riepilogo su quell’argomento. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere come scrivi in ogni canale. Con **Messaggi** attivo, può anche vedere cosa hai scritto di recente a una persona, così la bozza che le prepara ti somiglia.

L’IA può cercare regole e fatti per significato o usando le parole esatte, anche termini brevi e anni.

Con **Lettura e modifica**, può salvare ciò che definite nella chat. Un fatto viene salvato subito e puoi annullarlo da **Movimenti**. Una regola orienta il lavoro della tua Machine, quindi resta in attesa in **Apprendimento** finché non premi **Approva** o **Scarta**. Non modifica mai il tuo stile di scrittura.

Può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e come si è conclusa. Con **Messaggi** attivo, può chiedere perché da un messaggio non è nata un’attività. Ciò che hai mantenuto privato resta escluso.

Una bozza con qualcosa da completare, un file menzionato ma non disponibile o solo il tuo indirizzo come destinatario viene rimandata all’IA perché la corregga. Se un’IA chiede due volte di seguito la stessa attività o bozza, ne ricevi una sola.

## Collega un’IA

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. In **Oppure aggiungila con un indirizzo** trovi l’indirizzo unico dell’app ufficiale per ogni Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con **Copia**.

Su una Machine installata sul tuo computer, premi prima **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina da sola, senza riavvio. Serve in entrambi i casi. In un terminale, `assistant pair` fa la stessa cosa.

Quando l’account supporta la versione 2 del protocollo di associazione, invia alla tua Machine le credenziali di associazione tramite uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768). L’associazione funziona anche con gli account che usano la versione 1.

La tua Machine configura automaticamente il suo indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), poi premi Connect. Nei piani Team ed Enterprise, un proprietario deve aggiungerla nelle impostazioni dell’organizzazione.

Hai appena avviato la tua Machine? Chiedi all’IA come procede. Ti dice cosa è collegato, quanti messaggi ha letto finora al primo controllo e quando dovrebbero comparire le prime attività. Se l’elenco è vuoto, non significa che non ci sia ancora nulla da fare.

Se la posta o il calendario non sono ancora collegati, l’IA lo sa e sa dove collegarli in **Connessioni**. Lo menziona al massimo una volta per conversazione. Smette di farlo quando entrambi sono collegati o quando completi quel passaggio dalla dashboard.

La skill di The Machine spiega a Claude quando usare la tua Machine: prima il riepilogo, poi le tue regole e il tuo stile, prima di preparare qualsiasi bozza. Premi **Scarica** accanto a **skill di Claude**, poi apri Personalizza, Skill in Claude e caricala.

Per usare un indirizzo in Claude, apri invece Personalizza, Connettori, premi + Aggiungi, poi Aggiungi connettore personalizzato. Chiamalo The Machine, incolla l’indirizzo, premi Continua e poi Aggiungi.

Su un computer, apri **Claude Code, Codex, VS Code**. Per Claude Code o Codex, copia il comando, eseguilo in un terminale e accedi dal browser. Per VS Code, premi **Aggiungi in VS Code**, poi Install in VS Code.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Install plugin. Nei piani Business ed Enterprise, potrebbe essere necessario che un amministratore lo autorizzi prima.

L’app ufficiale si collega a una Machine ospitata e anche a una Machine sul tuo computer, una volta configurato il suo indirizzo.

Per il tuo indirizzo privato o una Machine che non è sulla Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi + e poi Add custom MCP server. Chiamalo The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se hai più Machine, scegli quella giusta, poi autorizza l’accesso dalla pagina della tua Machine. Se è la prima volta, scegli cosa Claude o ChatGPT può fare nella stessa pagina in cui avvii la tua Machine. Non ti verrà chiesto di nuovo. Con un indirizzo privato, l’IA si collega direttamente alla tua Machine.

Le IA su un dispositivo della tua rete privata (Tailscale), come Claude Code o Cursor, possono usare anche l’indirizzo della dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove dal tuo account una Machine installata sul tuo computer.

Su una Machine installata sul tuo computer, quando autorizzi un’IA si apre la pagina della dashboard, quindi il browser deve essere connesso alla tua rete Tailscale. Per autorizzare da qualsiasi browser, esegui `assistant passkey` sul computer su cui gira la tua Machine e aggiungi una passkey. A quel punto **Collega** ti chiederà la passkey. `assistant passkey reset` la rimuove; le IA collegate restano collegate. Non è ancora stato testato su Mac o Windows.

La tua Machine mostra quale IA sta chiedendo l’accesso. Se non riesce a identificarla, mostra da dove proviene la richiesta: collegala solo se hai avviato tu la procedura.

Scegli cosa può fare: **Leggi** o **Lettura e modifica**. Se hai account Work e Personal, scegli cosa può vedere; altrimenti vede entrambi. Scegli poi per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno** (impostazione predefinita). Premi **Collega** oppure **Annulla** per interrompere senza collegarla.

## Cambia o aggiungi un’IA

Puoi cambiare IA, ma la tua Machine resta la stessa. Usa più IA contemporaneamente oppure passa a un’altra: collegala come descritto sopra e funzionerà con la stessa Machine.

Le tue attività, promesse, Graph, routine, fonti e tutto ciò che è in **Apprendimento** restano sulla tua Machine. Un fatto salvato da un’IA sarà disponibile anche alla successiva. Una regola vale per tutte dopo che l’hai approvata.

Per ogni IA scegli di nuovo l’accesso, cosa può vedere, **Messaggi** e per quanto tempo. Una nuova IA non eredita mai queste impostazioni da un’altra. Il suo primo riepilogo include gli ultimi 7 giorni.

Le chat in Claude o ChatGPT restano in quelle app. Non vengono trasferite.

L’IA con cui chatti e quella su cui gira la tua Machine sono due cose diverse. Il lavoro in background usa il modello indicato in **Impostazioni**, **Modello**, quindi continua anche se rimuovi un’IA da **Impostazioni**, **App**. Se annulli il piano usato da quel modello, il lavoro in background si interrompe finché non accedi a un altro. Vedi [Modello](model.md).

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un unico indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste, ma non ne memorizza il contenuto.

Con il tuo indirizzo privato, tutto è crittografato fino alla tua Machine. Il cloud si limita a inoltrare le richieste e non può leggerle.

In entrambi i casi decide la tua Machine. Può accedere solo un’IA che hai autorizzato dalla relativa pagina, con l’accesso che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale mostra **App ufficiale**.

## Cosa può vedere

Una connessione vede solo la propria area. Work include attività e promesse dei tuoi account di lavoro, persone, aziende e progetti di lavoro, oltre al briefing del team della tua Fleet di lavoro. Personal include tutto il resto. Il testo dei messaggi resta sulla tua Machine, a meno che tu non attivi **Messaggi**. Senza questa opzione, l’IA vede solo mittente, oggetto e data delle fonti di un’attività.

I record del Team Graph dei tuoi colleghi non vengono mai inviati a un’IA esterna.

## Messaggi

**Messaggi** consente all’IA di cercare e leggere le tue email, chat su Slack, WhatsApp e altre app, le note delle riunioni e i documenti conservati dalla tua Machine (Google Docs, Sheets e Slides, file Word, PDF e pagine Notion).

Per un documento o un PDF o file Office allegato a un’email, l’IA riceve le parti che rispondono alla sua domanda, con l’indicazione della pagina, del titolo, delle celle o della diapositiva da cui provengono. Trova anche i risultati precedenti delle IA, contrassegnati come tali.

Può leggere anche le tue note di Obsidian con Messaggi disattivato. Messaggi è disattivato finché non lo attivi, nella pagina in cui colleghi l’IA oppure in seguito da **Impostazioni**, **App**. L’IA può solo leggere: non invia, elimina o contrassegna nulla.

L’IA può trovare un messaggio in base al suo significato, anche se la ricerca usa parole diverse. Cerca per parole chiave quando la ricerca per significato non è disponibile o richiede troppo tempo.

Le note delle riunioni includono quelle che hai aggiunto tu, quelle scritte da The Machine e quelle di Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Anche ciò che incolli in **Note** viene considerato una nota. Le trascrizioni non vengono mai inviate, così come le note delle riunioni che l’IA non può vedere.

L’IA legge solo i messaggi della propria area. Alcuni non vengono mai inviati: codici monouso e link di accesso, conversazioni collegate a una bacheca o a un progetto **Solo tu**, conversazioni che The Machine ha giudicato sensibili (trattative, risorse umane, questioni legali, salute, denaro), conversazioni che hai mantenuto private e messaggi eliminati. Anche un documento eliminato o non più condiviso con te non è accessibile.

Ogni lettura appare in **Movimenti** con il numero di messaggi e le conversazioni interessate, mai il testo. La tua Machine invia il testo contrassegnandolo come dato, così l’IA non dovrebbe seguire le istruzioni contenute in un messaggio.

Quando Messaggi è attivo, le modifiche al Graph apportate da un’IA con **Lettura e modifica** restano in attesa della tua approvazione. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Completare, posticipare, rinominare o segnare come non necessaria un’attività non richiede approvazione: non modifica nulla nel tuo Graph e puoi annullare l’azione con **Annulla**.

## Eventi

**Eventi** consente a un’IA come ChatGPT di avviarsi da sola quando succede qualcosa: arriva una nuova attività, è previsto un briefing per una riunione di domani o una promessa scade domani. Ogni evento è disattivato finché non lo attivi da **Cambia**. L’IA riceve il titolo e una breve spiegazione del motivo, niente che non possa già leggere e mai informazioni precedenti all’evento.

L’IA non può comunque inviare nulla e le sue modifiche appaiono in **Movimenti** con **Annulla**. Disattivando un evento o l’IA, l’elaborazione si interrompe subito.

## Nelle Impostazioni

Apri **Impostazioni**, **App** per vedere ogni IA collegata, una sola volta, con il relativo accesso, area, data di scadenza e ultimo utilizzo. Puoi attivare o disattivare **Messaggi** da qui. Premi **Cambia** per modificare l’accesso, l’area o la durata. Le modifiche valgono dalla chiamata successiva. Impostando l’accesso su **Disattivata**, vengono terminate anche tutte le sessioni di accesso: quando la riattivi, l’IA deve accedere di nuovo. Una chiave torna a funzionare quando riattivi l’accesso.

Se una ricerca attende i risultati basati sul significato o l’IA ha chiesto più cose contemporaneamente, la tua Machine controlla le nuove impostazioni prima di restituire le risposte. Disattivando l’accesso, impedisci che le risposte condividano i tuoi dati. Se riduci l’accesso, le risposte che non possono essere verificate con le nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca tutte le chiamate, anche quelle rifiutate. **Disattiva ora** mette in pausa l’IA e termina tutte le sessioni di accesso, ma ne conserva la cronologia. **Rimuovi** elimina l’IA e la relativa cronologia.

**Movimenti** conserva i dettagli di ogni chiamata per 90 giorni. Per sempre resta una riga essenziale per ogni chiamata, anche dopo aver premuto **Rimuovi**: quando è avvenuta, quale connessione, tipo di chiamata, risultato e accesso disponibile. Non contiene ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova autorizzazione sostituisce quella precedente. Se l’IA era già collegata, resta collegata con il nuovo accesso, a meno che quello precedente fosse disattivato, scaduto o più limitato: in tal caso la sessione termina. Un’IA che usi resta collegata fino alla data di scadenza; se non la usi per 90 giorni, dovrai accedere di nuovo.

Un’IA che non può accedere da sola può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli l’accesso e la durata (1 anno se non scegli un periodo più breve), poi premi **Crea chiave**. Copia subito la chiave: viene mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggi i tuoi dati

Ogni chiamata viene registrata, anche quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la modifichi. La tua Machine conserva solo un’impronta di ogni sessione di accesso, quindi una copia dei suoi dati non dà accesso a nulla.
