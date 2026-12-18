---
title: Impostazioni
area: settings
summary: Dove trovare ogni impostazione, dalla modalità chiara alla sicurezza e al tuo account.
covers: settings:general
code: dashboard.html
order: 1
translated: c9e8722fba2d64e1
---
Apri **Impostazioni** con l’icona a forma di ingranaggio in alto. Le schede:

- **Account**: **I tuoi indirizzi** (quelli che ti identificano) e **Esci**, in alto. Se usi una Machine ospitata, trovi anche il tuo piano, le fatture, i backup, Fleet, gli amici, l’accesso e i dati, con **Annulla il piano** e **Elimina l’account** in fondo. Se usi una Machine sul tuo computer, collegata al Network, trovi Fleet, il nome utente, gli amici e l’accesso, ciascuno con un link che apre quella sezione del tuo account (accedi lì), e **Elimina l’account** in fondo. Se non l’hai ancora collegata: **Unisciti al Network**, in alto. Vedi [Piani e fatturazione](plans-and-billing.md).
- **Generale**: lingua e area geografica, questo dispositivo, input vocale, il browser della tua Machine, Fleet, esportazione e importazione, e la versione in uso. Se non c’è la scheda Account, **Unisciti al Network** si trova in fondo.
- **Sicurezza**: Standard o Careful. Vedi [Livelli di sicurezza](security-levels.md). C’è anche **Accesso per l’assistenza**, quando è attivo: vedi [Contatta l’assistenza](get-support.md#support-access).
- **Movimenti**: tutto quello che The Machine ha fatto per te, dal più recente. Vedi [Movimenti](activity.md).
- **Notifiche**: dove ricevi le notifiche e il tuo orario di lavoro. Vedi [Notifiche](notifications.md) e [Orario di lavoro](work-hours.md).
- **Scrittura**: firme e il tuo modo di scrivere. Vedi [Scrittura](writing.md).
- **Skill**: guide che la tua Machine segue. Vedi [Skill](skills.md).
- **App**: le app di The Machine per il telefono e il computer, poi Claude, ChatGPT e le altre IA a cui ti sei collegato, e cosa può fare ciascuna. Sul computer sono elencate le app desktop per Windows, Mac e Linux, con **Scarica** per Windows e Linux e **Mac App Store** per Mac. È indicata anche l’app per **Questo computer**. Vedi [L’app mobile](mobile-app.md), [L’app desktop](desktop-app.md) e [Collega altre IA](ai-connections.md).
- **Modello**: l’IA che legge e prepara bozze per te, e i suoi limiti. Vedi [Modello](model.md). C’è anche **Codex e Claude Code**: vedi [Passa a Claude Code o Codex](hand-to-agent.md). E, più sotto, **Ricerca per significato**.

Le schede senza contenuti sono nascoste.

## Generale

- **Lingua e area geografica**: la tua **Area geografica** determina il formato di date, orari e numeri (24 ott o 24 ottobre). **Formato dell’ora** sceglie il formato a 12 ore (2:05 PM) o a 24 ore (14:05). Le attività, i messaggi di Telegram, il riepilogo e i messaggi Fleet seguono queste impostazioni. Una Machine ospitata parte dal fuso orario scelto al momento della registrazione.
- **Lingua**: English, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 o Русский. La lingua iniziale è quella del browser. La dashboard, la Guida, le notifiche, Telegram, il riepilogo settimanale e le attività che la tua Machine scrive cambiano lingua appena la selezioni. I testi precedenti non cambiano. I membri del team ricevono le domande su Fleet e Fleet di famiglia nella propria lingua, mentre le bozze per altre persone restano nella lingua della conversazione.
- **Questo dispositivo**: **Installa l’app**, **Notifiche** con **Invia una prova** e **Modalità chiara**, solo per questo browser o telefono. Vedi [Installa l’app e attiva le notifiche](phone-app.md). Su [Omarchy](omarchy.md) trovi anche **Tema Omarchy**.
- **Input vocale**: come le parole che pronunci diventano testo e quale voce usa Talk live. Vedi [Input vocale](voice-input.md) e [Parla dal vivo](talk-live.md).
- **Apri il browser della Machine ↗**: il browser che la tua Machine usa per siti come LinkedIn.
- **Regole Fleet**: vedi [Regole di condivisione](sharing-rules.md).
- **Esporta**:
  - **Tutto**: tutto ciò che la tua Machine sa, in un unico file crittografato, da trasferire o conservare. Usa **Importa** per importare un file. Vedi [Sposta su un altro computer](moving.md).
  - **Conoscenze per un’altra IA**: ciò che la tua Machine ha imparato, in file leggibili da qualsiasi IA. Vedi [Conoscenze per un’altra IA](knowledge-export.md).

## Versione

La versione in uso sulla tua Machine. Gli aggiornamenti si installano automaticamente. Quando è disponibile una nuova versione su una Machine ospitata, **Aggiorna ora** la installa subito. Ci vogliono alcuni minuti e i tuoi dati restano al sicuro.

Sul tuo computer, un’attività pianificata ogni notte installa ogni nuova versione firmata su Linux, Windows e macOS. Se un aggiornamento non riesce o resta indietro di una settimana, te lo segnala un’attività. Vedi [Esegui The Machine sul tuo computer](self-hosted-setup.md).

## Ricerca per significato

In **Impostazioni**, **Modello**. Trova email, messaggi e note in base all’argomento, non solo alle parole usate. Su una Machine ospitata, la ricerca viene eseguita da una piccola IA direttamente sulla Machine e non viene inviato nulla altrove. È attiva da 8 GB di memoria. Con 4 GB, attivala con l’interruttore. Usa circa mezzo gigabyte di memoria, quindi può rallentare una Machine molto impegnata. Se è disattivata, la preparazione di un’attività continua a cercare messaggi pertinenti usando le parole.

Sul tuo computer, è il blocco `embeddings` in `config.json`. Riavvia la Machine dopo una modifica.

## Su questa Machine

Quando la tua Machine è in esecuzione sul tuo computer, alcune operazioni si svolgono lì, da terminale:

- Il file delle impostazioni, `config.json`: tutte le impostazioni in un unico posto. Riavvia la Machine dopo una modifica.
- `assistant connect`: aggiunge una fonte, come `assistant connect gmail` o `assistant connect outlook`.
- `assistant telegram on` o `off`: messaggi su Telegram. Vedi [Telegram](telegram.md).
- `assistant doctor`: controlla tutto e stampa una soluzione per ogni problema.

## I tuoi indirizzi

Tutti gli indirizzi che la Machine ha trovato e che ti appartengono: i tuoi account, gli alias di Gmail o Outlook, il tuo calendario e i tuoi profili Slack e Intercom. Le email e le riunioni provenienti da uno qualsiasi di questi indirizzi risultano tue. **Rimuovi** quelli che non ti appartengono.

Un indirizzo condiviso, come info@ o un gruppo Google, non viene mai considerato tuo automaticamente. Gli indirizzi di cui la Machine non è sicura si trovano in **Forse tuoi**. Scegli una voce:

- **Mio: rispondo solo io**: l’indirizzo risulta tuo. Le email che ricevi lì possono diventare attività.
- **Del team: rispondono anche altri**: l’indirizzo non risulta tuo. Le email inviate solo a quell’indirizzo non creano attività né bozze per te. Contribuiscono comunque al Graph.
- **Non è mio**: l’indirizzo non verrà considerato tuo.

Scegli in base a chi risponde oggi. Una casella del team, come support@, appartiene al team. Una come partnerships@, a cui rispondi solo tu, è tua. Cambia la scelta quando iniziano a rispondere anche altre persone.

**Cambia** nella riga dell’indirizzo ti permette di modificare la scelta in seguito. Il tuo indirizzo di accesso personale è sempre tuo.

### I domini della tua azienda

I domini dei tuoi indirizzi personali vengono considerati domini della tua azienda. Ne usi anche un altro, per esempio acme.co oltre ad acme.com? Inseriscilo in **I domini della tua azienda** e premi **Aggiungi**.

Le persone con quegli indirizzi vengono considerate colleghe, mai clienti: le loro conversazioni non compaiono nel Graph del team e non viene creata un’organizzazione per loro. **Rimuovi** elimina il dominio. Non puoi aggiungere domini di email gratuite come gmail.com.

Un alias Gmail che ti appartiene può anche essere indicato come **Da** in una bozza, se Gmail conferma che puoi inviare email usando quell’alias. Vedi [Gmail](gmail.md#what-it-can-send).
