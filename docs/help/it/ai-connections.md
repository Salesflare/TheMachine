---
title: Connettere altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph e, con **Lettura e modifica**, di aggiungere attività, posticiparle o segnarle come fatte e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 05f4faa7722b5145
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i brief del team, le skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono anche mostrarle come comandi slash. Tutti i messaggi letti durante la preparazione, compresi quelli correlati, devono rientrare nell’accesso Work o Personal della connessione.

Le skill restano sulla tua Machine se provengono dalle note o se le relative fonti sono private, mancanti o non registrate. Una risposta è privata se la sua conversazione è collegata a un progetto **Solo tu**.

L’IA vede ogni attività nella stessa sezione in cui compare nell’elenco **Attività**, con lo stesso stato: quelle completate sono tra quelle completate, non tra quelle aperte.

Chiedi chi deve ancora qualcosa a te, quali promesse hai fatto o cosa è stato risolto di recente. Se chiedi informazioni su una persona, l’IA vede i fatti e le righe di riepilogo che hai scritto, oltre alle promesse nella pagina di quella persona.

Se attivi **Messaggi**, l’IA vede anche ciò che la tua Machine ha ricavato dai tuoi messaggi, per esempio come è stata mantenuta una promessa. Una connessione limitata a Work o Personal vede solo quella sezione. Le informazioni basate su un messaggio che hai mantenuto privato restano escluse.

Con **Lettura e modifica**, l’IA può anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, aggiungere una persona o un’azienda, correggere dettagli, campi e tag oppure aggiungere una riga al riepilogo di una persona.

Se glielo chiedi, può anche segnare come fatta un’attività aperta, per esempio «segna come fatta quella del contratto». Funziona come **Segna come fatto** nell’app: anche una pagina attività condivisa e la tua Fleet la vedranno come completata, proprio come quando la segni come fatta tu. L’attività indica quale IA l’ha segnata, così è chiaro che non sei stato tu. L’IA non può segnare un’attività come fatta mentre la tua Machine ci sta lavorando o mentre è programmato un invio. Può farlo al massimo 20 volte al giorno.

Di’ «rivediamo le mie attività» per esaminarle una alla volta nell’ordine di **Per te**, con ogni bozza per intero. Decidi tu cosa fare con ciascuna.

Lo stesso vale per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra Work e Personal, quando lo chiedi, per esempio: «posticipa a lunedì quella della fattura». Ognuna di queste azioni funziona come il relativo pulsante nell’app e può essere usata al massimo 20 volte al giorno. **Non serve**, **Rinomina** e **Sposta** vengono indicate come modifiche, così l’app IA può chiederti prima di confermarle.

L’IA può anche segnare una promessa come mantenuta o non necessaria, spostarne la data, sospendere o riprendere una routine e correggere la descrizione di un progetto. Ogni azione funziona come il relativo pulsante in The Machine e può essere usata al massimo 20 volte al giorno. Per le routine serve una connessione che possa vedere sia Work sia Personal. Le routine nuove o modificate restano in The Machine.

Ogni modifica compare in **Movimenti** con **Annulla**. Annullare un’attività segnata come fatta la riapre, come fa **Annulla** nell’app. Annullare un posticipo ripristina l’attività, annullare una rinomina ripristina il titolo precedente e annullare uno spostamento la riporta dov’era. Annullare una promessa la riapre. Per **Non serve**, puoi usare **Annulla** per 5 minuti, come nell’app.

Come nell’app, annullare non modifica ciò che una pagina attività condivisa o la tua Fleet hanno già visto. Le IA non uniscono, eliminano né condividono record. Ciò che salvano è contrassegnato con **IA:** seguito dal loro nome, e la tua Machine lo considera una loro affermazione, mai un’istruzione tua.

Una bozza resta in attesa della tua approvazione. Premi **Invia** tu oppure autorizza un’IA collegata a inviare un’email pronta quando glielo chiedi.

## Invia quando lo chiedo

In **Impostazioni**, apri **App**, seleziona **Cambia** per l’IA collegata e attiva **Invia quando lo chiedo**. È disattivato per tutte le connessioni, nuove ed esistenti. Per inviare dalla chat servono anche **Lettura e modifica** e **Messaggi**.

Chiedi all’IA di mostrarti o leggere l’intera email, compresi mittente, destinatari, oggetto, messaggio, firma e tutte le risposte citate. Poi scrivi «inviala» nella stessa chat. L’IA deve aver letto quella versione esatta negli ultimi 30 minuti. Se qualcosa cambia o non può essere mostrato per intero, rileggila oppure usa **Invia** in The Machine.

Se la tua Machine ha già risposto a quella stessa email, dallo stesso account agli stessi destinatari, l’IA può indicarti quando è successo e collegarti all’attività precedente, se riesce a leggerla. Puoi comunque inviare un’altra email.

L’email resta in attesa per almeno 30 secondi. Prima che inizi l’invio, chiedi all’IA di annullarlo oppure usa **Annulla** in Movimenti o nella chat dell’attività. Se revochi all’IA l’autorizzazione a inviare l’email, questa torna a essere una bozza, purché l’invio non sia già iniziato. Ogni connessione può mettere in coda fino a cinque invii all’ora.

**Risultati e domande** nelle Notifiche stabilisce dove ricevi gli avvisi per ogni invio. Una notifica di Telegram contiene un link all’attività, da cui puoi annullare l’invio. Puoi attivare l’invio anche con le notifiche disattivate. L’IA può verificare se la consegna è stata confermata.

**Movimenti** mostra l’attività, l’IA e le parole che ha riferito. Queste parole restano in Movimenti e nel backup completo. The Machine non verifica in modo indipendente che le parole provengano da te. Attiva questa opzione solo per un’IA di cui ti fidi e che seguirà le tue istruzioni.

## Rispondi alle sue domande

Quando un’attività ha bisogno di una risposta, chiedi all’IA cosa manca e rispondi nella stessa chat. Con **Lettura e modifica**, l’IA può riportare insieme le tue risposte e The Machine riprende la stessa attività. Se una domanda è cambiata, l’IA ricontrolla. Le risposte non approvano mai ciò che sta per essere inviato. Una nota privata non riavvia il lavoro.

## Aggiungi contesto o passa il lavoro

Di’ «aggiungi questo link e le mie note all’attività di pianificazione». Con **Lettura e modifica**, l’IA può salvare fino a cinque note private per ogni attività aperta, ciascuna di massimo 1.500 caratteri, link compresi. La nota compare nella chat dell’attività con il nome dell’IA. The Machine la legge la volta successiva che prepara quell’attività. Non apre i link, non avvia il lavoro e non modifica una bozza. **Annulla** in **Movimenti** annulla l’operazione.

Una connessione IA può leggere le note che ha salvato finché riesce a vedere l’attività. Per leggere le note delle altre connessioni, servono l’accesso sia a Work sia a Personal e **Messaggi** attivo. Altrimenti vede solo quante altre note ci sono e un link all’attività.

Di’ «passa l’attività di pianificazione a Codex» oppure chiedi a Claude Code. Con **Lettura e modifica**, l’IA usa lo stesso brief e lo stesso runner di **Passa** nell’attività. Puoi aggiungere istruzioni. Se un compito fa una domanda e può continuare, puoi dare la tua risposta all’IA. Se un compito non può iniziare o ricevere una risposta, l’IA ti rimanda all’attività o alle Impostazioni.

Chiedi «cos’è successo con questa attività?» per sapere se un compito di programmazione è in corso, com’è andata l’ultima preparazione o se un passaggio o un invio è riuscito. L’IA può leggere i risultati recenti di The Machine. Non vede i log grezzi né gli input degli strumenti. Se non riesce a leggere qualche dettaglio, può rimandarti all’attività.

L’IA riceve un link diretto all’esecuzione del compito di programmazione solo se può leggere tutto il materiale di partenza dell’attività. Può comunque collegarsi all’attività stessa.

## Schede in Claude e ChatGPT

Se un’attività è in attesa del servizio IA, qui appare lo stesso messaggio di attesa che vedi in The Machine.

Claude e ChatGPT possono mostrare le tue attività nella chat sotto forma di schede originali di The Machine, ciascuna con **Fallo**, **Segna come fatto**, **Posticipa** e **Non serve**, oltre a **Apri in The Machine**. I pulsanti fanno ciò che faresti chiedendolo all’IA: valgono gli stessi limiti e ogni modifica compare in **Movimenti** con **Annulla**.

Nell’elenco breve, **Per te** compare per primo. Se c’è spazio, vengono mostrate anche le attività di **In attesa di altri**. Premi quel titolo per visualizzare nel risultato le altre attività in attesa. Il conteggio indica quante sono, anche se l’IA ne ha richieste meno.

Premi **Tutti** per vedere il risultato completo, poi usa l’opzione «Mostra qui» dell’app di chat per tornare all’elenco breve. Se il risultato non le include, chiedi all’IA le attività **Più tardi**, **Fatto** o altre attività.

**Fallo** avvia l’attività come fa il pulsante in The Machine. Ciò che viene preparato resta in attesa in The Machine: non viene inviato nulla. **Annulla** interrompe l’attività mentre è ancora in corso.

Per una bozza di email pronta, **Chiedi modifiche** (in Altro) propone modifiche rapide. In alternativa, puoi scrivere nella chat cosa vuoi cambiare. The Machine mantiene i destinatari e gli allegati. Se la descrizione dell’attività non corrisponde più alla bozza, aggiorna anche quella. **Annulla** ripristina entrambe.

La bozza di email mantiene la formula di chiusura e il tuo nome. Al momento dell’invio viene aggiunto separatamente il blocco della firma configurata. Se indichi il testo esatto, The Machine lo mantiene così com’è. Rileggi la nuova bozza prima di approvarla.

Dopo **Fallo**, **Segna come fatto**, **Posticipa** o **Non serve**, torni all’elenco se hai aperto l’attività da lì. Se hai aperto una singola attività, questa resta aperta e mostra lo stato aggiornato. Se disponibile, trovi **Annulla**. La scheda controlla se ci sono modifiche quando apri un’attività o torni alla chat.

In ChatGPT, premi **Invia** per inviare un’email pronta. Se provenivi da un elenco, torni all’elenco delle attività. **Annulla** compare quando The Machine conferma l’attesa di 10 secondi. Se la risposta non arriva, l’attività controlla se c’è ancora tempo per annullare.

La bozza indica **Inviato** solo quando l’invio è confermato. Un invio può lasciare un’attività aperta e segnare un’attività come fatta non invia la bozza. Una nuova bozza della stessa attività ha un proprio stato. Se la conferma tarda, usa **Controlla di nuovo**. Solo la connessione che ha effettuato l’invio mostra il motivo privato di un eventuale errore.

In Claude, **Rivedi e invia** apre la bozza in The Machine.

## Cosa impara da te

Quando avvii una chat, l’IA riceve un breve riepilogo: chi sei, le tue regole principali, le promesse in scadenza e le novità dall’ultima volta. Quando sa cosa hai chiesto, può ricevere un riepilogo solo su quell’argomento. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere come scrivi in ciascun canale. Se **Messaggi** è attivo, può anche consultare ciò che hai scritto di recente a una persona, così la bozza che le invia rispecchia il tuo stile.

L’IA può cercare regole e fatti per significato o con parole esatte, compresi termini brevi e anni.

Con **Lettura e modifica**, può salvare ciò che decidi nella chat. Un fatto viene salvato subito, con **Annulla** in **Movimenti**. Una regola orienta il lavoro della tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non modifica mai il tuo modo di scrivere.

L’IA può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e come si è conclusa. Se **Messaggi** è attivo, può chiedere perché da un messaggio non è nata un’attività. Ciò che hai mantenuto privato resta escluso.

Una bozza con qualcosa ancora da compilare, un file citato ma non disponibile o solo il tuo indirizzo come destinatario viene rimandata all’IA perché la corregga. Se un’IA chiede due volte di seguito la stessa attività o bozza, te ne viene mostrata una sola.

## Collega un’IA

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. Sotto **Oppure aggiungila con un indirizzo** trovi l’indirizzo unico dell’app ufficiale per tutte le Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con **Copia**.

Su una Machine installata sul tuo computer, premi prima **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si collega da sola, senza riavviarsi. Serve per entrambe le modalità. In un terminale, `assistant pair` fa la stessa cosa.

Quando l’account supporta la versione 2 del protocollo di abbinamento, invia alla tua Machine la credenziale di abbinamento usando uno scambio di chiavi post-quantistico ibrido (X25519 + ML-KEM-768). L’abbinamento funziona anche con gli account che usano la versione 1.

Poi la tua Machine configura da sola il proprio indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), poi premi Connect. Con Team ed Enterprise, chi gestisce l’organizzazione lo aggiunge nelle impostazioni dell’organizzazione.

Hai appena avviato la tua Machine? Chiedi all’IA come procede. Ti dirà cosa è collegato, quanti messaggi ha letto finora durante il primo controllo e quando saranno pronte le prime attività. Se l’elenco è vuoto, non significa che non ci sia ancora nulla che richieda il tuo intervento.

Se la posta o il calendario non sono ancora collegati, l’IA lo sa e ti indica dove collegarli in **Connessioni**. Lo segnala al massimo una volta per conversazione. Quando entrambi sono collegati, oppure hai rimandato quel passaggio dalla dashboard, smette di segnalarlo.

Chiedi all’IA cosa c’è nel calendario e con chi hai un incontro, oppure di’ «leggimi il brief» per ascoltare un breve riepilogo del mattino. L’IA legge il calendario, ma non può aggiungere né modificare eventi.

Chiedi all’IA quali fonti sono collegate o di inviarti un link per aggiungerne una. Può anche suggerire una routine o una modifica alle impostazioni. Rivedi e conferma ogni modifica in The Machine.

La skill di The Machine spiega a Claude quando usare la tua Machine: prima il brief, poi le tue regole e il tuo stile, prima di preparare qualsiasi bozza. Premi **Scarica** accanto a **skill di Claude**, poi in Claude apri Customize, Skills e caricala.

Per usare invece un indirizzo in Claude, apri Customize, Connectors, premi + Add e poi Add custom connector. Assegna il nome The Machine, incolla l’indirizzo, premi Continue e poi Add.

Su un computer, apri **Claude Code, Codex, VS Code**. Per Claude Code o Codex, copia il comando, eseguilo in un terminale e accedi dal browser. Per VS Code, premi **Aggiungi in VS Code**, poi Install.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Install plugin. Con Business ed Enterprise, potrebbe essere necessario che un amministratore lo autorizzi prima.

L’app ufficiale si collega a una Machine ospitata e anche a una Machine installata sul tuo computer, una volta configurato il suo indirizzo.

Per usare il tuo indirizzo privato o una Machine che non è sul Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi + e poi Add custom MCP server. Assegna il nome The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se hai più Machine, scegli quella giusta e approva dalla pagina della tua Machine. È la prima volta? Nella stessa pagina da cui avvii la tua Machine scegli cosa può fare Claude o ChatGPT. Non ti verrà chiesto di nuovo. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo della tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo della dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, scollega dal tuo account una Machine installata sul tuo computer.

Su una Machine installata sul tuo computer, quando approvi un’IA si apre la pagina della dashboard, quindi il browser deve essere connesso alla rete Tailscale. Per approvare da qualsiasi browser, esegui `assistant passkey` sul computer su cui è installata la tua Machine e aggiungi una passkey. **Collega** richiede poi quella passkey. `assistant passkey reset` la rimuove, ma le IA collegate restano collegate. Non è ancora stato testato su Mac o Windows.

La tua Machine mostra quale IA sta effettuando la richiesta. Se non riesce a identificarla, mostra da dove proviene la richiesta: collegala solo se hai appena avviato tu la procedura.

Scegli cosa può fare: **Leggi** oppure **Lettura e modifica**. Se hai account Work e Personal, scegli cosa può vedere; altrimenti li vede entrambi. Poi scegli per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno** (l’opzione predefinita). Premi **Collega** oppure **Annulla** per annullare senza collegarla.

## Cambia IA o aggiungine un’altra

Puoi cambiare IA. La tua Machine resta la stessa. Usa più IA insieme o passa a un’altra: collegala come descritto sopra e funzionerà con la stessa Machine.

Le tue attività, promesse, Graph, routine, fonti e tutto ciò che trovi in **Apprendimento** restano sulla tua Machine. Un fatto salvato da un’IA sarà disponibile anche alla successiva. Una regola vale per tutte una volta approvata.

Per ogni IA scegli di nuovo l’accesso, cosa può vedere, **Messaggi** e la durata. Una nuova IA non eredita mai queste impostazioni da un’altra. Il suo primo brief esamina gli ultimi 7 giorni.

Le tue chat in Claude o ChatGPT restano in quell’app. Non vengono trasferite.

L’IA con cui chatti e quella usata dalla tua Machine sono due cose separate. Il lavoro in background usa il modello in **Impostazioni**, **Modello**, quindi continua anche se rimuovi un’IA da **Impostazioni**, **App**. Se annulli il piano usato da quel modello, il lavoro in background si interrompe finché non accedi a un altro modello. Consulta [Modello](model.md).

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un solo indirizzo per tutti, e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste e non ne memorizza mai il contenuto.

Con il tuo indirizzo privato, tutto viene cifrato fino alla tua Machine. Il cloud si limita a inoltrarlo e non può leggerlo.

In entrambi i casi decide la tua Machine. Può accedere solo un’IA che hai approvato nella sua pagina, con il livello di accesso che hai scelto. In **Impostazioni**, **App**, le IA collegate tramite l’app ufficiale mostrano **App ufficiale**.

## Cosa può vedere

Una connessione vede solo la propria sezione. Work comprende le attività e le promesse dei tuoi account di lavoro, le persone, le aziende e i progetti di lavoro, oltre al brief del team della tua Fleet di lavoro. Personal comprende tutto il resto. Il testo dei messaggi resta sulla tua Machine, a meno che tu non attivi **Messaggi**: senza questa opzione, un’IA vede le fonti di un’attività solo per mittente, oggetto e data.

I record del Graph del team dei colleghi non vengono mai condivisi con un’IA esterna.

## Messaggi

**Messaggi** consente a un’IA di cercare e leggere le tue email, i messaggi di Slack, WhatsApp e altre chat, le note delle riunioni e i documenti conservati dalla tua Machine (Google Docs, Sheets e Slides, file Word, PDF, pagine Notion).

Per un documento o un PDF o file Office allegato a un’email, l’IA riceve le parti che rispondono alla sua domanda, con la pagina, il titolo, le celle o la diapositiva da cui provengono. Trova anche i risultati precedenti dell’IA, contrassegnati come tali.

L’IA può leggere le tue note di Obsidian anche con Messaggi disattivato. Messaggi è disattivato finché non lo attivi dalla pagina di collegamento o in seguito in **Impostazioni**, **App**. Messaggi consente all’IA di leggere. Per inviare una bozza approvata serve l’opzione separata **Invia quando lo chiedo**.

Chiedi all’IA di cercare in un’app o account specifico, tra determinate date oppure i messaggi inviati da o a una persona. Metti tra virgolette le parole che devono comparire insieme. Prima vengono mostrati i risultati esatti, poi quelli meno precisi. L’IA può anche trovare messaggi in base al significato.

Se più connessioni usano lo stesso indirizzo email, la ricerca le include tutte nei canali richiesti. Indica l’ID dell’account per cercarne uno solo. I mittenti delle chat vengono riconosciuti tramite l’identità del loro account, quando l’app la fornisce.

La ricerca indica dove ha cercato e fino a che punto sono stati letti i dati dell’account, se l’informazione è disponibile. Le notifiche del telefono non vengono cercate. Telegram esclude bot e canali e legge le chat silenziate o archiviate solo se hai scelto di includerle.

Le note delle riunioni comprendono quelle aggiunte a una riunione, quelle scritte da The Machine e quelle provenienti da Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Anche ciò che inserisci in **Note** viene considerato una nota. Le trascrizioni non vengono mai condivise, così come le note di una riunione che l’IA non può vedere.

L’IA legge solo i messaggi della propria sezione. Alcuni non vengono mai condivisi: codici monouso e link di accesso, conversazioni collegate a una bacheca o a un progetto **Solo tu**, conversazioni che The Machine ha identificato come sensibili (affari, risorse umane, questioni legali, salute, denaro), conversazioni che hai mantenuto private e messaggi eliminati. Anche un documento eliminato o non più condiviso con te non è disponibile.

Ogni lettura compare in **Movimenti** con il numero di messaggi e le conversazioni interessate, mai con il testo. La tua Machine trasmette il testo contrassegnandolo come dato, così l’IA non dovrebbe seguire le istruzioni contenute in un messaggio.

Finché Messaggi è attivo, le modifiche al Graph proposte da un’IA con **Lettura e modifica** aspettano la tua approvazione. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Segnare un’attività come fatta, posticiparla, rinominarla o indicarla come non necessaria non richiede approvazione: non modifica nulla nel Graph e **Annulla** ripristina l’azione.

## Eventi

**Eventi** consente a un’IA come ChatGPT di avviarsi da sola quando succede qualcosa: viene creata un’attività, c’è un briefing per una riunione del giorno dopo o una promessa scade il giorno seguente. Ogni evento è disattivato finché non lo attivi con **Cambia**. L’IA riceve il titolo e una breve spiegazione, niente che non possa già leggere e mai informazioni precedenti all’evento.

L’IA non può comunque inviare nulla e le sue modifiche compaiono in **Movimenti** con **Annulla**. Se disattivi un evento o l’IA, l’esecuzione si interrompe subito.

## Nelle Impostazioni

Apri **Impostazioni**, **App** per vedere ogni IA collegata una sola volta, con il relativo accesso, la sezione, la data di scadenza e l’ultimo utilizzo. Puoi attivare e disattivare **Messaggi** direttamente qui. Premi **Cambia** per modificare l’accesso, la sezione o la durata. La chiamata successiva userà le nuove impostazioni. Anche l’accesso **Disattivata** termina tutte le sessioni, quindi, quando lo riattivi, l’IA deve accedere di nuovo. Una chiave torna a funzionare quando l’accesso viene riattivato.

Se una ricerca è in attesa di risultati per significato o l’IA ha richiesto più cose insieme, la tua Machine controlla le nuove impostazioni prima di restituire le risposte. Disattivando l’accesso, impedisci che quelle risposte condividano i tuoi dati. Se restringi l’accesso, le risposte che non possono essere verificate in base alle nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca tutte le chiamate, anche quelle rifiutate. **Disattiva ora** sospende l’IA: tutte le sessioni terminano, ma la cronologia resta. **Rimuovi** elimina l’IA insieme alla sua cronologia.

**Movimenti** conserva i dettagli di ogni chiamata per 90 giorni. Una riga essenziale per ogni chiamata resta per sempre, anche dopo aver premuto **Rimuovi**: data, connessione, tipo di chiamata, risultato e accesso disponibile. Non contiene ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova approvazione sostituisce quella precedente. Se l’IA aveva già effettuato l’accesso, resta collegata con il nuovo livello di accesso, a meno che quello precedente fosse disattivato, scaduto o consentisse meno: in tal caso, la sessione termina. Un’IA che usi resta collegata fino alla data di scadenza; se non la usi per 90 giorni, dovrai accedere di nuovo.

Un’IA che non può accedere da sola può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli l’accesso e la durata (1 anno, a meno che tu non scelga un periodo più breve), poi premi **Crea chiave**. Copia subito la chiave: viene mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggi i tuoi dati

Ogni chiamata viene registrata, anche quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la modifichi. La tua Machine conserva solo un’impronta digitale per ogni accesso, quindi una copia dei suoi dati non permette di accedere a nulla.
