---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph e, con **Lettura e modifica**, di aggiungere attività, posticiparle, segnarle come fatte e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 3d3365c32d8a65f9
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i brief del team, le skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono anche mostrarle come comandi slash. Ogni messaggio letto durante la preparazione, compresi quelli correlati, deve rientrare nell’accesso Work o Personal della connessione.

Le skill restano sulla tua Machine se provengono da note o se le loro fonti sono private, mancanti o non sono state registrate. Una risposta è privata se la conversazione è collegata a un progetto **Solo tu**.

L’IA vede ogni attività nella lista **Attività** in cui si trova, con lo stesso stato: quelle che risultano fatte sono insieme a quelle completate, non a quelle aperte.

Con **Lettura e modifica**, può anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, correggere dettagli, campi e tag oppure aggiungere una riga al riepilogo di una persona.

Può anche segnare come fatta un’attività aperta se glielo chiedi, ad esempio «segna come fatta quella del contratto». Funziona come **Segna come fatta** nell’app: anche una pagina attività condivisa e la tua Fleet la vedono come completata, proprio come quando la segni fatta tu. L’attività indica quale IA l’ha segnata, così sai che non sei stato tu. L’IA non può segnare un’attività come fatta mentre la tua Machine ci sta lavorando o se è programmato un invio, e può farlo al massimo 20 volte al giorno.

Lo stesso vale per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra Work e Personal, quando glielo chiedi, ad esempio: «posticipa a lunedì quella della fattura». Ognuna di queste azioni funziona come il relativo pulsante nell’app, al massimo 20 volte al giorno. Le azioni Non serve, Rinomina e Sposta sono indicate come modifiche, così la tua app IA può chiederti prima di confermarle.

L’IA può anche segnare una promessa come fatta o come non necessaria, spostarne la data, sospendere o riprendere una routine e correggere la descrizione di un progetto. Ogni azione funziona come il relativo pulsante in The Machine, al massimo 20 volte al giorno. Per le routine serve una connessione che possa vedere sia Work sia Personal. Le routine nuove o modificate restano in The Machine.

Ogni modifica appare in **Movimenti**, con l’opzione **Annulla**. Annullando un’attività segnata come fatta, la riapri, proprio come con **Annulla** nell’app. Se annulli un posticipo, l’attività torna com’era; se annulli una rinomina, viene ripristinato il titolo precedente; se annulli uno spostamento, l’attività torna al posto di prima. Annullando una promessa, la riapri. Per Non serve puoi annullare l’azione entro 5 minuti, come nell’app.

Come nell’app, Annulla non può ritirare ciò che una pagina attività condivisa o la tua Fleet hanno già visto. L’IA non unisce, elimina né condivide mai record. Ciò che salva è contrassegnato con **IA:** seguito dal suo nome e la tua Machine lo considera una sua affermazione, mai una tua istruzione.

Una bozza resta in attesa finché non la leggi e premi tu **Invia**. Un’IA collegata non invia mai messaggi e non svolge mai un’attività al posto tuo.

## Cosa impara da te

Quando inizia una chat, l’IA riceve un breve riepilogo: chi sei, le tue regole principali, le promesse in scadenza e le novità dall’ultima volta. Una volta capito cosa hai chiesto, può ottenere un riepilogo su quel solo argomento. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere il tuo stile di scrittura per ogni canale.

L’IA può cercare regole e fatti per significato o usando le parole esatte, anche termini brevi e anni.

Con **Lettura e modifica**, può salvare ciò che decidi nella chat. Un fatto viene salvato subito e puoi annullarlo con **Annulla** in **Movimenti**. Una regola guida il lavoro della tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non cambia mai il tuo modo di scrivere.

Può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e com’è andata a finire. Con **Messaggi** attivo, può chiedere perché un messaggio non ha generato un’attività. Ciò che hai mantenuto privato resta escluso.

Una bozza con qualcosa da completare, un file citato ma non disponibile o solo il tuo indirizzo come destinatario viene rimandata all’IA perché la corregga. Se un’IA richiede due volte di seguito la stessa attività o bozza, ne ricevi una sola.

## Collega un’IA

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. In **Oppure aggiungila con un indirizzo** trovi l’indirizzo unico dell’app ufficiale per ogni Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con l’opzione **Copia**.

Su una Machine installata sul tuo computer, premi prima **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina da sola, senza riavviarsi. Serve per entrambe le modalità. In un terminale, `assistant pair` fa la stessa cosa.

Se l’account supporta la versione 2 del protocollo di abbinamento, invia alla tua Machine le credenziali di abbinamento usando uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768). L’abbinamento funziona anche con gli account che usano la versione 1.

La tua Machine configura quindi da sola il suo indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** o apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), poi premi **Collega**. Con Team ed Enterprise, è un proprietario ad aggiungerla nelle impostazioni dell’organizzazione.

Hai appena avviato la tua Machine? Chiedi all’IA come sta andando. Ti dirà cosa è collegato, quanti messaggi ha letto finora nella prima analisi e più o meno quando saranno disponibili le tue prime attività. Se la lista è ancora vuota, non significa che non ci sia già qualcosa da fare.

La skill di The Machine indica a Claude quando usare la tua Machine: prima il riepilogo, poi le tue regole e il tuo stile, prima di scrivere qualsiasi cosa. Premi **Scarica** accanto a **skill di Claude**; poi, in Claude, apri **Personalizza**, **Skill** e caricala.

Per usare un indirizzo in Claude, invece, apri **Personalizza**, **Connettori**, premi **+ Aggiungi**, poi **Aggiungi connettore personalizzato**. Chiamalo The Machine, incolla l’indirizzo, premi **Continua**, poi **Aggiungi**.

Per ChatGPT, premi **Aggiungi in ChatGPT** o apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi **Installa plugin**. Con Business ed Enterprise, potrebbe essere necessario che un amministratore lo autorizzi prima.

L’app ufficiale si collega a una Machine ospitata e, una volta configurato il suo indirizzo, anche a una Machine sul tuo computer.

Per usare il tuo indirizzo privato o una Machine che non è sul Network, aggiungi un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi +, poi **Aggiungi server MCP personalizzato**. Chiamalo The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi **Crea come plugin**. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se ne hai più di una, scegli questa Machine, poi approva la connessione dalla pagina della tua Machine. È la prima volta che la usi? Scegli cosa può fare Claude o ChatGPT nella stessa pagina in cui avvii la tua Machine: non ti verrà chiesto di nuovo. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo della tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo della tua dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove nuovamente dal tuo account una Machine installata sul tuo computer.

La tua Machine mostra quale IA sta effettuando la richiesta. Se non riesce a identificarla, mostra da dove proviene la richiesta: collegala solo se hai appena avviato la procedura.

Scegli cosa può fare: **Leggi** o **Lettura e modifica**. Se hai account Work e Personal, scegli cosa può vedere. Poi scegli per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno** (l’opzione predefinita). Premi **Collega** oppure **Annulla** per tornare indietro senza collegarla.

## Cambia o aggiungi un’IA

Puoi cambiare IA, la tua Machine resta la stessa. Usane diverse contemporaneamente oppure passa a un’altra: collegala come descritto sopra e funzionerà con la stessa Machine.

Le tue attività, promesse, Graph, routine, fonti e tutto ciò che trovi in **Apprendimento** restano sulla tua Machine. Un fatto che salvi da un’IA sarà disponibile anche per la successiva. Una regola si applica a tutte le IA dopo che l’hai approvata.

Per ogni IA scegli di nuovo l’accesso, cosa può vedere, **Messaggi** e la durata. Una nuova IA non eredita mai queste impostazioni da un’altra. Il suo primo riepilogo copre gli ultimi 7 giorni.

Le chat in Claude o ChatGPT restano in quell’app. Non vengono trasferite.

L’IA con cui chatti e quella su cui si basa la tua Machine sono due cose distinte. Le attività in background usano il modello indicato in **Impostazioni**, **Modello**, quindi continuano anche se rimuovi un’IA da **Impostazioni**, **App**. Se annulli il piano che usa quel modello, le attività in background vengono sospese finché non accedi a un altro piano. Vedi [Modello](model.md).

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un unico indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste e non ne memorizza mai il contenuto.

Con il tuo indirizzo privato, tutto viene cifrato fino alla tua Machine. Il cloud si limita a inoltrare i dati e non può leggerli.

In entrambi i casi, è la tua Machine a decidere. Può accedere solo un’IA che hai approvato dalla sua pagina, con i permessi che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale mostra **App ufficiale**.

## Cosa può vedere

Una connessione vede solo la propria area. Work comprende le attività e le promesse dei tuoi account di lavoro, le persone, le aziende e i progetti di lavoro, oltre al brief del team della tua Fleet di lavoro. Personal comprende tutto il resto. Il testo dei messaggi resta sulla tua Machine, a meno che tu non attivi **Messaggi**: senza questa opzione, l’IA vede le fonti di un’attività solo in base a mittente, oggetto e data.

I record del Graph del team dei tuoi colleghi non vengono mai condivisi con un’IA esterna.

## Messaggi

**Messaggi** consente a un’IA di cercare e leggere le tue email, i messaggi di Slack, WhatsApp e altre chat, oltre ai documenti che la tua Machine conserva (Google Docs, Sheets e Slides, file Word, PDF e pagine Notion).

Per un documento o per un PDF o un file Office allegato a un’email, l’IA riceve le parti che rispondono alla sua domanda, con la pagina, il titolo, le celle o la diapositiva da cui provengono. Trova anche i risultati precedenti delle IA, indicati come tali.

Può leggere le tue note di Obsidian anche con Messaggi disattivato. Messaggi è disattivato finché non lo attivi, dalla pagina di collegamento o in seguito in **Impostazioni**, **App**. L’IA può solo leggere: non invia, elimina o contrassegna nulla.

L’IA può trovare un messaggio in base al suo significato, anche se la ricerca usa parole diverse. Cerca per parole chiave quando la ricerca per significato non è disponibile o richiede troppo tempo.

Legge solo i messaggi della sua area. Alcuni non vengono mai condivisi: codici monouso e link di accesso; conversazioni collegate a una bacheca o a un progetto **Solo tu**; conversazioni che The Machine ha identificato come sensibili (accordi, risorse umane, questioni legali, salute, denaro); conversazioni che hai mantenuto private; e messaggi eliminati. Anche un documento eliminato o non più condiviso con te non è più disponibile.

Ogni lettura appare in **Movimenti** con il numero di messaggi e le conversazioni interessate, ma mai con il loro testo. La tua Machine passa il testo all’IA indicandolo come dato, così l’IA non dovrebbe seguire le istruzioni scritte in un messaggio.

Quando Messaggi è attivo, le modifiche al Graph di un’IA con **Lettura e modifica** restano in attesa della tua conferma. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Segnare un’attività come fatta, posticiparla, rinominarla o contrassegnarla come non necessaria non richiede conferma: non modifica nulla nel tuo Graph e puoi annullare l’azione con **Annulla**.

## Eventi

**Eventi** consente a un’IA, come ChatGPT, di avviarsi da sola quando succede qualcosa: viene creata una nuova attività, c’è un briefing per una riunione del giorno dopo o una promessa è in scadenza il giorno successivo. Ogni evento è disattivato finché non lo attivi in **Cambia**. L’IA riceve quindi il titolo e una breve spiegazione, senza informazioni che non potesse già leggere e mai informazioni precedenti all’evento.

L’IA non può comunque inviare nulla e le sue modifiche appaiono in **Movimenti**, con l’opzione **Annulla**. Disattivando un evento o l’IA, l’attività si interrompe subito.

## Nelle impostazioni

Apri **Impostazioni**, **App** per vedere una volta ciascuna IA collegata, con il relativo accesso, l’area, la data di scadenza e l’ultimo utilizzo. Puoi attivare o disattivare **Messaggi** direttamente lì. Premi **Cambia** per modificare l’accesso, l’area o la durata. Le modifiche si applicano alla richiesta successiva. Se imposti l’accesso su **Disattivata**, vengono terminati anche tutti gli accessi e l’IA dovrà accedere di nuovo quando lo riattivi. Una chiave continua a funzionare quando l’accesso viene riattivato.

Se una ricerca è in attesa di risultati per significato o l’IA ha richiesto più cose contemporaneamente, la tua Machine controlla le nuove impostazioni prima di restituire le risposte. Disattivando l’accesso, impedisci che le risposte condividano i tuoi dati. Se riduci l’accesso, le risposte che non possono essere verificate con le nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca ogni richiesta, comprese quelle rifiutate. **Disattiva ora** sospende l’IA: tutti gli accessi vengono terminati, ma la cronologia resta. **Rimuovi** la elimina insieme alla cronologia.

**Movimenti** conserva i dettagli di ogni richiesta per 90 giorni. Una riga essenziale per ogni richiesta resta per sempre, anche dopo aver premuto **Rimuovi**: data e ora, connessione, tipo di richiesta, esito e accesso disponibile. Non contiene nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova autorizzazione sostituisce quella precedente. Se l’IA era già collegata, resta collegata con il nuovo accesso, a meno che quello precedente fosse disattivato, scaduto o più limitato: in tal caso, l’accesso termina. Un’IA che usi resta collegata fino alla data di scadenza; se non la usi per 90 giorni, dovrai accedere di nuovo.

Un’IA che non può accedere da sola può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli l’accesso e la durata (1 anno, a meno che tu non ne scelga una più breve), poi premi **Crea chiave**. Copia subito la chiave: viene mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggi i tuoi dati

Ogni richiesta viene registrata, comprese quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la modifichi. La tua Machine conserva solo un’impronta di ogni accesso, quindi una copia dei suoi dati non consente di accedere.
