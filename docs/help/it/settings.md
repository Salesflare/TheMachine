---
title: Impostazioni
area: settings
summary: Dove trovare ogni impostazione, dalla modalità chiara alla sicurezza e al tuo account.
covers: settings:general
code: dashboard.html
order: 1
translated: 25c91cae69b14b0e
---
Apri **Impostazioni** con l’icona a forma di ingranaggio in alto. Le schede:

- **Account**: **I tuoi indirizzi** (quelli che risultano tuoi) e **Esci**, in alto. Se usi una Machine ospitata, trovi anche il piano, le fatture, i backup, Fleet, gli amici, l’accesso e i dati, con **Annulla il piano** e **Elimina l’account** in fondo. Se usi una Machine sul tuo computer, collegata al Network, trovi Fleet, il nome utente, gli amici e l’accesso, ognuno con un link alla relativa sezione del tuo account (dove puoi accedere), e **Elimina l’account** in fondo. Se non hai ancora effettuato il collegamento, trovi **Unisciti al Network** in alto. Vedi [Piani e fatturazione](plans-and-billing.md).
- **Generale**: lingua e area geografica, questo dispositivo, input vocale, il browser della tua Machine, Fleet, esportazione e importazione e la versione in uso. Se non c’è la scheda Account, **Unisciti al Network** si trova in fondo.
- **Sicurezza**: Standard o Attenta. Vedi [Livelli di sicurezza](security-levels.md). C’è anche **Accesso per l’assistenza**, quando è attivo: vedi [Contatta l’assistenza](get-support.md#support-access).
- **Movimenti**: tutto ciò che The Machine ha fatto per te, dal più recente. Vedi [Movimenti](activity.md).
- **Notifiche**: dove ricevi le notifiche e il tuo orario di lavoro. Vedi [Notifiche](notifications.md) e [Orario di lavoro](work-hours.md).
- **Scrittura**: firme e stile di scrittura. Vedi [Scrittura](writing.md).
- **App**: le app di The Machine per il telefono e il computer, poi Claude, ChatGPT e le altre IA che hai collegato, e cosa possono fare. Sul computer trovi l’app desktop per Windows, Mac e Linux, con **Scarica** per Windows e Linux e **Mac App Store** per Mac. È indicata anche quella per **Questo computer**. Vedi [L’app mobile](mobile-app.md), [L’app desktop](desktop-app.md) e [Collega altre IA](ai-connections.md).
- **Modello**: l’IA che legge e prepara bozze per te, e i suoi limiti. Vedi [Modello](model.md). Qui trovi anche **Codex e Claude Code**: vedi [Passa a Claude Code o Codex](hand-to-agent.md). E, più sotto, **Ricerca per significato**.

Le schede senza contenuti non vengono mostrate.

## Generale

- **Lingua e area geografica**: con **Area geografica** scegli come visualizzare date, orari e numeri (24 ott o 24 ottobre). **Formato dell’ora** permette di scegliere tra il formato a 12 ore (2:05 PM) e quello a 24 ore (14:05). Le attività, Telegram, il riepilogo e i messaggi Fleet seguono entrambe le impostazioni. Per una Machine ospitata si usa il fuso orario scelto al momento dell’iscrizione.
- **Lingua**: English, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 o Русский. All’inizio viene usata la lingua del browser. La dashboard, la guida, le notifiche, Telegram, il riepilogo settimanale e le attività che la tua Machine scrive cambiano lingua appena fai la tua scelta. I testi precedenti restano invariati. Le altre persone del team ricevono le domande su Fleet e Fleet di famiglia nella propria lingua, mentre le bozze per gli altri restano nella lingua della conversazione.
- **Questo dispositivo**: **Installa l’app**, **Notifiche** con **Invia una prova** e **Modalità chiara**, solo per questo browser o telefono. Vedi [Installa l’app e attiva le notifiche](phone-app.md). Su [Omarchy](omarchy.md) trovi anche **Tema Omarchy**. Da metà dicembre ai primi di gennaio, **Look delle feste** disattiva la neve e il cappello del robot.
- **Input vocale**: come le parole che dici diventano testo e quale voce usa Talk live. Vedi [Input vocale](voice-input.md) e [Parla dal vivo](talk-live.md).
- **Apri il browser della Machine ↗**: il browser che la tua Machine usa per siti come LinkedIn.
- **Regole Fleet**: vedi [Regole di condivisione](sharing-rules.md).
- **Esporta**:
  - **Tutto**: tutto ciò che la tua Machine sa, in un unico file crittografato, da trasferire o conservare. Usa **Importa** per importare un file. Vedi [Sposta su un altro computer](moving.md).
  - **Conoscenze per un’altra IA**: ciò che la tua Machine ha imparato, in file leggibili da qualsiasi IA. Vedi [Conoscenze per un’altra IA](knowledge-export.md).

## Versione

La versione in uso sulla tua Machine. Gli aggiornamenti si installano automaticamente. Quando una nuova versione è pronta su una Machine ospitata, **Aggiorna ora** la installa subito. L’operazione richiede qualche minuto e i tuoi dati restano al sicuro.

Sul tuo computer, un’attività notturna installa ogni nuova versione firmata su Linux, Windows e macOS. Se un aggiornamento non riesce o resta indietro di una settimana, te lo segnala con un’attività. Vedi [Esegui The Machine sul tuo computer](self-hosted-setup.md).

## Ricerca per significato

In **Impostazioni**, **Modello**. Trova email, messaggi e note in base all’argomento, non solo alle parole usate. Su una Machine ospitata se ne occupa una piccola IA che gira direttamente sulla Machine, senza inviare nulla altrove. È attiva a partire da 8 GB di memoria. Con 4 GB, puoi attivarla con l’interruttore. Usa circa mezzo gigabyte di memoria, quindi può rallentare una Machine molto impegnata. Se è disattivata, la preparazione di un’attività cerca comunque i messaggi correlati in base alle parole.

Sul tuo computer, si trova nel blocco `embeddings` di `config.json`. Riavvia la Machine dopo ogni modifica.

## Su questa Machine

Quando la tua Machine gira sul tuo computer, alcune operazioni si eseguono lì, in un terminale:

- Il file delle impostazioni, `config.json`: tutte le impostazioni in un unico posto. Riavvia la Machine dopo ogni modifica.
- `assistant connect`: aggiungi una fonte, come `assistant connect gmail` o `assistant connect outlook`.
- `assistant telegram on` o `off`: messaggi su Telegram. Vedi [Telegram](telegram.md).
- `assistant doctor`: controlla tutto e mostra una soluzione per ogni problema.

## I tuoi indirizzi

Tutti gli indirizzi che la tua Machine ha trovato: i tuoi account, gli alias di Gmail o Outlook, il tuo calendario e i tuoi profili Slack e Intercom. Le email e le riunioni provenienti da uno qualsiasi di questi indirizzi risultano tue. Seleziona **Rimuovi** per un indirizzo che non ti appartiene.

Un indirizzo condiviso, come info@ o un Google Group, non risulta mai tuo automaticamente. Se la tua Machine non è sicura, lo trovi in **Forse tuoi**. Scegli una delle opzioni:

- **Mio: rispondo solo io**: l’indirizzo risulta tuo. Le email ricevute lì possono diventare tue attività.
- **Del team: rispondono anche altri**: l’indirizzo non risulta tuo. Le email inviate solo a quell’indirizzo non generano attività né bozze per te. Continuano comunque a contribuire al Graph.
- **Non è mio**: l’indirizzo non risulterà tuo.

Scegli in base a chi risponde oggi. Una casella del team come support@ appartiene al team. Una come partnerships@, a cui rispondi solo tu, è tua. Cambia l’opzione se iniziano a rispondere anche altre persone.

Seleziona **Cambia** nella riga dell’indirizzo per modificare l’opzione in seguito. Il tuo indirizzo di accesso personale risulta sempre tuo.

### I domini della tua azienda

I domini dei tuoi indirizzi personali risultano appartenere alla tua azienda. Ne usi anche un altro, come acme.co oltre ad acme.com? Inseriscilo in **I domini della tua azienda** e premi **Aggiungi**.

Le persone con quegli indirizzi risultano colleghe, mai clienti: le loro conversazioni non compaiono nel Graph del team e non viene creata un’organizzazione per loro. Seleziona **Rimuovi** per eliminare di nuovo il dominio. Non puoi aggiungere domini di servizi email gratuiti come gmail.com.

Un alias Gmail tuo può anche essere indicato come **Da** in una bozza, se Gmail conferma che puoi inviare email da quell’indirizzo. Vedi [Gmail](gmail.md#what-it-can-send).
