---
title: Impostazioni
area: settings
summary: Dove trovare ogni impostazione, dalla modalità chiara alla sicurezza e al tuo account.
covers: settings:general
code: dashboard.html
order: 1
translated: 5e07aafff603877a
---
Apri **Impostazioni** con l’icona a forma di ingranaggio in alto. Le schede:

- **Account**: in alto trovi **I tuoi indirizzi** (quelli che risultano tuoi) e **Esci**. Su una Machine ospitata trovi anche il piano, le fatture, i backup, Fleet, gli amici, l’accesso e i dati, con **Disdici il piano** e **Elimina l’account** in fondo. Su una Machine sul tuo computer, collegata al Network, trovi Fleet, il nome utente, gli amici e l’accesso, ciascuno con un link alla relativa sezione del tuo account (accedi da lì), e **Elimina l’account** in fondo. Se non hai ancora effettuato il collegamento, trovi **Unisciti al Network** in alto. Vedi [Piani e fatturazione](plans-and-billing.md).
- **Generale**: lingua e area geografica, questo dispositivo, input vocale, il browser della tua Machine, Fleet, esportazione e importazione, e la versione in uso. Se non c’è la scheda Account, **Unisciti al Network** è in fondo.
- **Sicurezza**: Standard o Attenta. Vedi [Livelli di sicurezza](security-levels.md). Quando è attivo, trovi anche **Accesso per l’assistenza**: vedi [Contatta l’assistenza](get-support.md#support-access).
- **Movimenti**: tutto quello che ha fatto The Machine per te, dal più recente. Vedi [Movimenti](activity.md).
- **Notifiche**: cosa ricevi e dove, e il tuo orario di lavoro. Vedi [Notifiche](notifications.md) e [Orario di lavoro](work-hours.md).
- **Scrittura**: firme e stile di scrittura. Vedi [Scrittura](writing.md).
- **App**: le app di The Machine per telefono e computer, poi Claude, ChatGPT e le altre IA che hai collegato, e le relative autorizzazioni. Su un computer trovi l’app desktop per Windows, Mac e Linux, con **Scarica** per Windows e Linux e **Mac App Store** per Mac. È indicata quella per **Questo computer**. Vedi [L’app mobile](mobile-app.md), [L’app desktop](desktop-app.md) e [Collega altre IA](ai-connections.md).
- **Modello**: l’IA che legge e prepara bozze per te, e i suoi limiti. Vedi [Modello](model.md). Trovi anche **Codex e Claude Code**: vedi [Passare a Claude Code o Codex](hand-to-agent.md). E, più sotto, **Ricerca per significato**.

Le schede senza contenuti sono nascoste.

## Generale

- **Lingua e area geografica**: **Area geografica** determina il formato di date, orari e numeri (24 ott o 24 ott). **Formato dell’ora** sceglie tra 12 ore (2:05 PM) e 24 ore (14:05). Le attività, Telegram, il riepilogo e i messaggi Fleet seguono entrambe le impostazioni. Una Machine ospitata usa il fuso orario scelto durante la registrazione.
- **Lingua**: English, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 o Русский. La lingua iniziale è quella del browser. La dashboard, la Guida, le notifiche, Telegram, il riepilogo settimanale e le attività che scrive la tua Machine cambiano lingua appena la selezioni. I testi precedenti restano invariati. Chi fa parte del tuo team riceve domande Fleet e Family nella propria lingua, mentre le bozze per altre persone restano nella lingua della conversazione.
- **Questo dispositivo**: **Installa l’app**, **Notifiche** con **Invia una prova** e **Modalità chiara**, solo per questo browser o telefono. Vedi [Installa l’app e attiva le notifiche](phone-app.md). Su [Omarchy](omarchy.md) trovi anche **Tema Omarchy**. Da metà dicembre ai primi di gennaio, **Look delle feste** disattiva la neve e il cappello del robot.
- **Input vocale**: come trasformare ciò che dici in testo e la voce di Talk live. Vedi [Input vocale](voice-input.md) e [Parla dal vivo](talk-live.md).
- **Apri il browser della Machine ↗**: il browser che la tua Machine usa per siti come LinkedIn.
- **Regole Fleet**: vedi [Regole di condivisione](sharing-rules.md).
- **Esporta**:
  - **Tutto**: tutto ciò che la tua Machine sa, in un unico file cifrato da trasferire o conservare. Usa **Importa** per caricarne uno. Vedi [Trasferire su un altro computer](moving.md).
  - **Conoscenze per un’altra IA**: ciò che la tua Machine ha imparato, in file leggibili da qualsiasi IA. Vedi [Conoscenze per un’altra IA](knowledge-export.md).

## Versione

La versione in uso sulla tua Machine. Gli aggiornamenti si installano automaticamente. Quando una nuova versione è pronta su una Machine ospitata, **Aggiorna ora** la installa subito. Ci vogliono alcuni minuti e i tuoi dati restano al sicuro. **Codice sorgente** apre il codice della versione in uso.

Sul tuo computer, un’attività pianificata installa ogni nuova versione firmata su Linux, Windows e macOS. Se un aggiornamento non va a buon fine o resta indietro di una settimana, te lo segnala un’attività. Vedi [Esegui The Machine sul tuo computer](self-hosted-setup.md).

## Ricerca per significato

In **Impostazioni**, **Modello**. Trova email, messaggi e note in base all’argomento, non solo alle parole che contengono. Su una Machine ospitata se ne occupa una piccola IA sulla Machine stessa, senza inviare nulla altrove. È attiva da 8 GB di memoria. Con 4 GB, attivala con l’interruttore. Usa circa mezzo gigabyte, quindi può rallentare una Machine molto impegnata. Se è disattivata, la preparazione di un’attività cerca comunque i messaggi pertinenti usando le parole.

Sul tuo computer, si trova nel blocco `embeddings` di `config.json`. Riavvia la Machine dopo ogni modifica.

## Sulla tua Machine

Quando la tua Machine è sul tuo computer, alcune operazioni si fanno lì, nel terminale:

- Il file delle impostazioni, `config.json`: tutte le impostazioni in un unico posto. Riavvia la Machine dopo ogni modifica.
- `assistant connect`: aggiungi una fonte, come `assistant connect gmail` o `assistant connect outlook`.
- `assistant telegram on` o `off`: messaggi su Telegram. Vedi [Telegram](telegram.md).
- `assistant doctor`: controlla tutto e stampa una soluzione per ogni problema. Mentre il motore di The Machine è in funzione, indica anche quanto ha fatto, cosa non è riuscito a fare e, se usi OpenClaw, cosa ha fatto OpenClaw, solo con numeri.

## I tuoi indirizzi

Tutti gli indirizzi che la tua Machine ha trovato: i tuoi account, gli alias Gmail o Outlook, il calendario e i profili Slack e Intercom. Le email e le riunioni ricevute da uno qualsiasi di questi indirizzi risultano tue. **Rimuovi** quelli che non ti appartengono.

Un indirizzo condiviso, come info@ o un Google Group, non risulta mai tuo automaticamente. Gli indirizzi di cui la Machine non è sicura compaiono in **Forse tuoi**. Scegli una delle opzioni:

- **Mio: rispondo solo io**: l’indirizzo risulta tuo. Le email che ricevi possono diventare tue attività.
- **Del team: rispondono anche altri**: l’indirizzo non risulta tuo. Le email inviate solo a quell’indirizzo non creano attività o bozze per te, ma contribuiscono comunque al Graph.
- **Non è mio**: l’indirizzo non risulterà tuo.

Scegli in base a chi risponde oggi. Una casella del team come support@ appartiene al team. Una casella come partnerships@ a cui rispondi solo tu è tua. Cambiala quando iniziano a rispondere anche altre persone.

**Cambia** nella riga dell’indirizzo ti permette di modificare la scelta in seguito. Il tuo indirizzo di accesso personale risulta sempre tuo.

### I domini della tua azienda

I domini dei tuoi indirizzi personali risultano della tua azienda. Usi anche un altro dominio, per esempio acme.co oltre ad acme.com? Scrivilo in **I domini della tua azienda** e premi **Aggiungi**.

Le persone con quegli indirizzi risultano colleghe, non clienti: le loro conversazioni non compaiono nel Graph del team e non viene creata alcuna organizzazione per loro. **Rimuovi** elimina il dominio. Non puoi aggiungere domini di email gratuite come gmail.com.

Un tuo alias Gmail può anche essere usato nel campo **Da** di una bozza, se Gmail conferma che puoi inviare email da quell’indirizzo. Vedi [Gmail](gmail.md#what-it-can-send).
