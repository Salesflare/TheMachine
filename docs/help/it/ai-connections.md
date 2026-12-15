---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph. Con Lettura e modifica possono aggiungere attività, posticiparle, segnarle come completate e fare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 90cd5ab836dc1ad5
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i brief del team, le skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono anche mostrarle come comandi slash. Ogni messaggio letto durante la preparazione, compresi quelli correlati, deve rientrare nell’accesso Lavoro o Personale della connessione.

Le skill restano sulla tua Machine se provengono da note o se le loro fonti sono private, mancanti o non registrate. Una risposta è privata se la sua conversazione è collegata a un progetto **Solo tu**.

Le IA vedono ogni attività nella stessa sezione in cui si trova nella tua lista **Attività**, con lo stesso stato: quelle che sembrano completate sono tra quelle completate, non tra quelle aperte.

Chiedi chi deve ancora darti qualcosa, cosa hai promesso o cosa è stato risolto di recente. Se chiedi di una persona, l’IA vede i fatti e le righe di riepilogo che hai scritto, oltre alle promesse nella pagina di quella persona.

Se attivi **Messaggi**, l’IA vede anche ciò che la tua Machine ha scritto a partire dai tuoi messaggi, per esempio come è stata mantenuta una promessa. Una connessione limitata a Lavoro o Personale vede solo quella parte. Le informazioni basate su un messaggio che hai tenuto privato restano escluse.

Con **Lettura e modifica**, l’IA può anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, correggere dettagli, campi e tag oppure aggiungere una riga al riepilogo di una persona.

Quando glielo chiedi, può anche segnare come completata un’attività aperta, per esempio: «segna come completata quella del contratto». Funziona come **Segna come completata** nell’app: anche una pagina attività condivisa e la tua Fleet la vedono come completata, proprio come quando la completi tu. L’attività indica quale IA l’ha segnata come completata, così sai che non sei stato tu. L’IA non può completarla mentre la tua Machine ci sta lavorando o se è programmata per l’invio. Può farlo al massimo 20 volte al giorno.

Di’ «rivediamo le mie attività» per esaminarle una alla volta, a partire dalla più urgente, con la bozza completa. Decidi tu cosa fare per ciascuna.

Lo stesso vale per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra Lavoro e Personale, quando lo chiedi, per esempio: «posticipa a lunedì quella della fattura». Ogni azione funziona come il relativo pulsante nell’app e si può usare al massimo 20 volte al giorno. Le azioni Non serve, Rinomina e Sposta vengono indicate come modifiche, così la tua app di IA può chiederti prima di confermarle.

L’IA può anche segnare una promessa come completata o non necessaria, spostarne la data, mettere in pausa o riprendere una routine e correggere la descrizione di un progetto. Ogni azione funziona come il relativo pulsante in The Machine e si può usare al massimo 20 volte al giorno. Per le routine serve una connessione che possa vedere sia Lavoro sia Personale. Le routine nuove o modificate restano in The Machine.

Ogni modifica compare in **Movimenti**, con **Annulla**. Annullando un’attività segnata come completata, la riapri, come con **Annulla** nell’app. Annullando un posticipo, l’attività torna com’era; annullando una rinomina, viene ripristinato il titolo precedente; annullando uno spostamento, l’attività torna dov’era. Annullando una promessa, la riapri. Puoi annullare Non serve per 5 minuti, come nell’app.

Come nell’app, Annulla non ritira ciò che una pagina attività condivisa o la tua Fleet hanno già visto. Le IA non uniscono, eliminano o condividono mai i record. Ciò che salvano viene contrassegnato con **IA:** e il loro nome. La tua Machine lo considera una loro affermazione, mai un’istruzione per te.

Una bozza resta in attesa finché non la leggi e premi tu Invia. Un’IA collegata non invia mai messaggi e non svolge mai le attività al posto tuo.

## Schede in Claude e ChatGPT

Claude e ChatGPT possono mostrare le tue attività nella chat sotto forma di schede di The Machine, con **Fallo**, **Segna come completata**, **Posticipa**, **Non serve** e **Apri in The Machine** su ciascuna scheda. Un pulsante fa ciò che fa una richiesta all’IA: valgono gli stessi limiti e ogni modifica compare in **Movimenti**, con **Annulla**.

**Fallo** avvia l’attività come farebbe il pulsante in The Machine. Ciò che viene preparato resta in attesa in The Machine. Non viene inviato nulla. Annulla interrompe l’attività mentre è ancora in corso.

Per una bozza di email pronta, **Chiedi modifiche** (sotto Altro) propone modifiche rapide. Puoi anche scrivere nella chat cosa vuoi cambiare. The Machine riscrive solo il testo della bozza e ti mostra quella nuova. Mantiene i destinatari e gli allegati. L’invio resta a te. Annulla ripristina la bozza precedente.

Dopo aver premuto un pulsante, la scheda mostra il risultato e **Annulla** è subito disponibile. Le tue azioni sulla scheda non contano ai fini del limite giornaliero dell’IA.

In ChatGPT, un’email pronta appare nella scheda con **Invia**. Viene inviata solo quando premi il pulsante, con qualche secondo per **Annulla**. L’IA non può inviarla. In Claude, **Rivedi e invia** apre la bozza in The Machine.

Questa funzione è in fase di test: `ai_apps` nella [guida alla configurazione](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) la attiva.

## Cosa impara da te

Quando inizia una chat, l’IA riceve un brief breve: chi sei, le tue regole principali, le promesse in scadenza e cosa è cambiato dall’ultima volta. Quando sa cosa hai chiesto, può ricevere un brief su quel solo argomento. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere come scrivi in ogni canale.

L’IA può cercare regole e fatti per significato o usando le parole esatte, compresi termini brevi e anni.

Con **Lettura e modifica**, può salvare ciò che stabilite nella chat. Un fatto viene salvato subito, con **Annulla** in **Movimenti**. Una regola orienta il lavoro della tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non cambia mai il tuo modo di scrivere.

L’IA può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e cosa ne è stato. Se attivi **Messaggi**, può chiedere perché da un messaggio non è nata un’attività. Ciò che hai tenuto privato resta escluso.

Se a una bozza manca qualcosa da compilare, se menziona un file che non è disponibile o se contiene solo il tuo indirizzo, l’IA la riceve di nuovo per correggerla. Se un’IA chiede due volte di seguito la stessa attività o bozza, ne ricevi una sola.

## Collega un’IA

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. Sotto **Oppure aggiungila con un indirizzo** trovi l’indirizzo dell’app ufficiale, uguale per ogni Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con **Copia**.

Su una Machine installata sul tuo computer, premi prima **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La Machine si abbina da sola, senza riavvio. Serve per entrambi i metodi. In un terminale, `assistant pair` fa la stessa cosa.

Se l’account supporta la versione 2 del protocollo di abbinamento, invia alla tua Machine le credenziali di abbinamento usando uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768). L’abbinamento funziona anche con gli account che usano la versione 1.

La tua Machine configura poi da sola il suo indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), poi premi Connect. Con i piani Team ed Enterprise, è un proprietario ad aggiungerla nelle impostazioni dell’organizzazione.

Hai appena avviato la tua Machine? Chiedi all’IA come procede. Ti dice cosa è collegato, quanti messaggi ha letto finora durante la prima analisi e quando dovrebbero essere pronte le prime attività. Se la lista è vuota, non significa che non ci sia ancora nulla che richieda il tuo intervento.

Se la posta o il calendario non sono ancora collegati, l’IA lo sa e sa dove collegarli in **Connessioni**. Lo segnala al massimo una volta per conversazione. Smette di farlo quando sono collegati entrambi o quando rimandi il passaggio dalla dashboard.

La skill di The Machine indica a Claude quando usare la tua Machine: prima il brief, poi le tue regole e il tuo stile, prima di preparare qualsiasi bozza. Premi **Scarica** accanto a **skill di Claude**, poi in Claude apri Customize, Skills e caricala.

Per usare un indirizzo in Claude, apri Customize, Connectors, premi + Add e poi Add custom connector. Chiamalo The Machine, incolla l’indirizzo, premi Continue e poi Add.

Su un computer, apri **Claude Code, Codex, VS Code**. Per Claude Code o Codex, copia il comando, eseguilo in un terminale e accedi dal browser. Per VS Code, premi **Aggiungi in VS Code**, poi Install.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Install plugin. Con i piani Business ed Enterprise, potrebbe essere necessario che un amministratore la autorizzi prima.

L’app ufficiale raggiunge una Machine ospitata e una Machine sul tuo computer, una volta configurato il suo indirizzo.

Per usare il tuo indirizzo privato o una Machine non collegata a Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi + e poi Add custom MCP server. Chiamalo The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se hai più di una Machine, scegli questa e approva la connessione nella pagina della tua Machine. È la prima volta? Scegli cosa Claude o ChatGPT può fare nella stessa pagina in cui avvii la Machine. Non ti verrà chiesto di nuovo. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo nella tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo della dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove dal tuo account una Machine installata sul tuo computer.

Su una Machine installata sul tuo computer, per approvare un’IA si apre la pagina della dashboard, quindi il browser deve essere connesso alla tua rete Tailscale. Per approvare da qualsiasi browser, esegui `assistant passkey` sul computer su cui è in esecuzione la Machine e aggiungi una passkey. Con **Collega** ti verrà chiesta la passkey. `assistant passkey reset` la rimuove, ma le IA collegate restano collegate. Non è ancora stato testato su Mac o Windows.

La tua Machine mostra quale IA sta chiedendo l’accesso. Se non riesce a identificarla, mostra da dove proviene la richiesta: collegala solo se l’hai appena avviata tu.

Scegli cosa può fare: **Leggi** o **Lettura e modifica**. Se hai account sia Lavoro sia Personale, scegli cosa può vedere; altrimenti li vede entrambi. Scegli poi per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno** (l’impostazione predefinita). Premi **Collega** oppure **Annulla** per rifiutare la richiesta.

## Cambia IA o aggiungine un’altra

Puoi cambiare IA, ma la tua Machine resta la stessa. Usa più IA contemporaneamente o passa a un’altra: collegala come descritto sopra e funzionerà con la stessa Machine.

Le tue attività, le promesse, il Graph, le routine, le fonti e tutto ciò che trovi in **Apprendimento** restano sulla tua Machine. Un fatto che salvi da un’IA sarà disponibile anche alla successiva. Una regola vale per tutte una volta approvata.

Per ogni IA, scegli di nuovo l’accesso, cosa può vedere, **Messaggi** e la durata. Una nuova IA non eredita queste impostazioni da un’altra. Il suo primo brief copre gli ultimi 7 giorni.

Le tue chat in Claude o ChatGPT restano in quell’app. Non vengono trasferite.

L’IA con cui chatti e quella su cui si basa la tua Machine sono due cose separate. Le attività in background usano il modello indicato in **Impostazioni**, **Modello**, quindi continuano anche se rimuovi un’IA da **Impostazioni**, **App**. Se annulli il piano a cui si appoggia quel modello, le attività in background si interrompono finché non accedi a un altro piano. Consulta [Modello](model.md).

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un solo indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste e non ne salva mai il contenuto.

Con il tuo indirizzo privato, tutto viene cifrato fino alla tua Machine. Il cloud si limita a inoltrarlo e non può leggerlo.

In entrambi i casi decide la tua Machine. Può accedere solo un’IA che hai approvato nella sua pagina, con le autorizzazioni che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale mostra **App ufficiale**.

## Cosa può vedere

Una connessione vede solo la propria area. Lavoro include le attività e le promesse degli account di lavoro, le persone, le aziende e i progetti di lavoro, oltre al brief del team della tua Fleet di lavoro. Personale include tutto il resto. Il testo dei messaggi resta sulla tua Machine a meno che tu non attivi **Messaggi**. Senza questa opzione, l’IA vede le fonti di un’attività solo tramite mittente, oggetto e data.

I record del Graph del team dei colleghi non vengono mai condivisi con un’IA esterna.

## Messaggi

**Messaggi** consente all’IA di cercare e leggere le tue email, i messaggi Slack, WhatsApp e le altre chat, oltre ai documenti conservati dalla tua Machine (Google Docs, Sheets e Slides, file Word, PDF, pagine Notion).

Per un documento o un PDF o file Office allegato a un’email, l’IA riceve le parti che rispondono alla sua domanda, con la pagina, il titolo, le celle o la diapositiva da cui provengono. Trova anche i risultati precedenti delle IA, indicati come tali.

L’IA può leggere anche le tue note di Obsidian con Messaggi disattivato. Messaggi resta disattivato finché non lo attivi, nella pagina in cui colleghi l’IA o in seguito da **Impostazioni**, **App**. L’IA può solo leggere: non invia, elimina o contrassegna nulla.

L’IA può trovare un messaggio in base al suo significato, anche se la ricerca usa parole diverse. Cerca per parole chiave quando la ricerca per significato non è disponibile o richiede troppo tempo.

L’IA legge solo i messaggi nella propria area. Alcuni non vengono mai condivisi: codici monouso e link di accesso, conversazioni collegate a una bacheca o a un progetto **Solo tu**, conversazioni che The Machine ha giudicato sensibili (trattative, risorse umane, questioni legali, salute, denaro), conversazioni che hai tenuto private e messaggi eliminati. Anche un documento eliminato o non più condiviso con te non è più accessibile.

Ogni lettura compare in **Movimenti**, con il numero di messaggi e le conversazioni coinvolte, ma mai il testo. La tua Machine passa il testo all’IA contrassegnandolo come dato, così l’IA non dovrebbe seguire le istruzioni scritte in un messaggio.

Quando Messaggi è attivo, le modifiche al Graph proposte da un’IA con **Lettura e modifica** restano in attesa della tua conferma. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Segnare un’attività come completata, posticiparla, rinominarla o segnarla come non necessaria non richiede conferma: non modifica il Graph e puoi annullare l’azione con **Annulla**.

## Eventi

**Eventi** consente a un’IA come ChatGPT di avviarsi da sola quando succede qualcosa: viene creata un’attività, c’è un briefing per una riunione di domani o una promessa scade domani. Ogni evento resta disattivato finché non lo attivi con **Cambia**. L’IA riceve il titolo e una breve spiegazione, niente che non potesse già leggere e mai informazioni precedenti all’evento.

L’IA non può comunque inviare nulla e le sue modifiche compaiono in **Movimenti**, con **Annulla**. Se disattivi un evento o l’IA, l’evento si interrompe subito.

## Nelle Impostazioni

Apri **Impostazioni**, **App** per vedere ogni IA collegata, una sola volta, con le relative autorizzazioni, area, data di scadenza e ultimo utilizzo. Puoi attivare o disattivare **Messaggi** direttamente da qui. Premi **Cambia** per modificare le autorizzazioni, l’area o la durata. La chiamata successiva userà le nuove impostazioni. Se imposti l’accesso su **Disattivata**, termini anche tutte le sessioni di accesso, quindi l’IA dovrà accedere di nuovo dopo la riattivazione. Una chiave continua a funzionare quando la riattivi.

Se una ricerca è in attesa dei risultati per significato o l’IA ha richiesto più informazioni insieme, la tua Machine controlla le nuove impostazioni prima di restituire le risposte. Disattivare l’accesso impedisce che le risposte condividano i tuoi dati. Se limiti l’accesso, le risposte che non possono essere verificate con le nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca ogni chiamata, comprese quelle rifiutate. **Disattiva ora** mette in pausa l’IA: tutte le sessioni di accesso terminano, ma la cronologia resta. **Rimuovi** la elimina insieme alla cronologia.

**Movimenti** conserva i dettagli di ogni chiamata per 90 giorni. Una riga essenziale per ogni chiamata resta per sempre, anche dopo **Rimuovi**: data e ora, connessione, tipo di chiamata, risultato e autorizzazioni disponibili. Non contiene nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova autorizzazione sostituisce quella precedente. Se l’IA era già collegata, resta collegata con le nuove autorizzazioni, a meno che quelle precedenti fossero disattivate, scadute o più limitate: in tal caso, la sessione termina. Un’IA che usi resta collegata fino alla data di scadenza. Se non la usi per 90 giorni, dovrai accedere di nuovo.

Un’IA che non può accedere da sola può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli le autorizzazioni e la durata (1 anno, a meno che tu non ne scelga una più breve), poi premi **Crea chiave**. Copia subito la chiave: viene mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggiti

Ogni chiamata viene registrata, comprese quelle rifiutate. Le connessioni scadute o disattivate vengono rifiutate finché non le modifichi. La tua Machine conserva solo un’impronta di ogni accesso, quindi una copia dei suoi dati non consente di accedere.
