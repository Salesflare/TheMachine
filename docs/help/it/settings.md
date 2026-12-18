---
title: Impostazioni
area: settings
summary: Dove trovare ogni impostazione, dalla modalità chiara alla sicurezza e al tuo account.
covers: settings:general
code: dashboard.html
order: 1
translated: 36a8792ad525d549
---
Apri **Impostazioni** con l’icona a forma di ingranaggio in alto. Le schede sono:

- **Account**: in alto trovi **I tuoi indirizzi** (quelli che vengono considerati tuoi) e **Esci**. Se hai una Machine ospitata, trovi anche il piano, le fatture, i backup, Fleet, gli amici, l’accesso e i dati, con **Annulla il piano** e **Elimina l’account** in fondo. Se la Machine è sul tuo computer e collegata al Network, trovi Fleet, nome utente, amici e accesso, ciascuno con un link alla sezione corrispondente del tuo account (accedi da lì), e **Elimina l’account** in fondo. Se non è ancora collegata, in alto trovi **Unisciti al Network**. Scopri di più in [Piani e fatturazione](plans-and-billing.md).
- **Generale**: lingua e area geografica, questo dispositivo, input vocale, il browser della tua Machine, Fleet, esportazione e importazione, e la versione installata. Se non c’è la scheda Account, **Unisciti al Network** si trova in fondo.
- **Sicurezza**: Standard o Attenta. Scopri di più in [Livelli di sicurezza](security-levels.md). Trovi anche **Accesso per l’assistenza**, quando è attivo: vedi [Contatta l’assistenza](get-support.md#support-access).
- **Movimenti**: tutto quello che The Machine ha fatto per te, dal più recente. Vedi [Movimenti](activity.md).
- **Notifiche**: cosa ti arriva e dove, e il tuo orario di lavoro. Vedi [Notifiche](notifications.md) e [Orario di lavoro](work-hours.md).
- **Scrittura**: firme e stile di scrittura. Vedi [Scrittura](writing.md).
- **Skill**: le guide che la tua Machine segue. Vedi [Skill](skills.md).
- **App**: le app di The Machine per il telefono e il computer, poi Claude, ChatGPT e le altre IA che hai collegato, con le relative autorizzazioni. Sul computer trovi l’app desktop per Windows, Mac e Linux, con **Scarica** per Windows e Linux e **Mac App Store** per Mac. È indicata anche l’app per **Questo computer**. Vedi [L’app mobile](mobile-app.md), [L’app desktop](desktop-app.md) e [Collega altre IA](ai-connections.md).
- **Modello**: l’IA che legge e prepara bozze per te, e i suoi limiti. Vedi [Modello](model.md). Trovi anche **Codex e Claude Code**: vedi [Passa a Claude Code o Codex](hand-to-agent.md). E, più sotto, **Ricerca per significato**.

Le schede senza contenuti non vengono mostrate.

## Generale

- **Lingua e area geografica**: **Area geografica** stabilisce come vengono visualizzati date, orari e numeri (24 ott o 24 ottobre). **Formato dell’ora** imposta il formato a 12 ore (2:05 PM) o a 24 ore (14:05). Attività, Telegram, il riepilogo e i messaggi Fleet seguono entrambe le impostazioni. Una Machine ospitata usa inizialmente il fuso orario scelto al momento della registrazione.
- **Lingua**: Inglese, Olandese, Francese, Tedesco, Spagnolo, Italiano, Portoghese (Brasile), 简体中文, 日本語, 한국어 o Русский. Inizialmente viene usata la lingua del browser. La dashboard, la guida, le notifiche, Telegram, il riepilogo settimanale e le attività che la tua Machine scrive cambiano lingua appena la selezioni. I testi precedenti restano invariati. I membri del team ricevono le domande Fleet e Fleet di famiglia nella propria lingua, mentre le bozze per altre persone restano nella lingua della conversazione.
- **Questo dispositivo**: **Installa l’app**, **Notifiche** con **Invia una prova** e **Modalità chiara**, solo per questo browser o telefono. Vedi [Installa l’app e attiva le notifiche](phone-app.md). Su [Omarchy](omarchy.md) trovi anche **Tema Omarchy**. Da metà dicembre ai primi di gennaio, **Look delle feste** disattiva la neve e il cappello del robot.
- **Input vocale**: come le parole che dici diventano testo e quale voce usa Talk live. Vedi [Input vocale](voice-input.md) e [Parla dal vivo](talk-live.md).
- **Apri il browser della Machine ↗**: il browser che la tua Machine usa per siti come LinkedIn.
- **Regole Fleet**: vedi [Regole di condivisione](sharing-rules.md).
- **Esporta**:
  - **Tutto**: tutto quello che la tua Machine sa, in un unico file crittografato, da trasferire o conservare. Usa **Importa** per importare un file. Vedi [Sposta su un altro computer](moving.md).
  - **Conoscenze per un’altra IA**: ciò che la tua Machine ha imparato, in file leggibili da qualsiasi IA. Vedi [Conoscenze per un’altra IA](knowledge-export.md).

## Versione

La versione in uso sulla tua Machine. Gli aggiornamenti si installano automaticamente. Quando una versione più recente è pronta su una Machine ospitata, **Aggiorna ora** la installa subito. L’operazione richiede alcuni minuti e i tuoi dati restano al sicuro.

Sul tuo computer, un processo notturno installa ogni nuova versione firmata su Linux, Windows e macOS. Un’attività ti avvisa se un aggiornamento non riesce o è in ritardo di una settimana. Vedi [Esegui The Machine sul tuo computer](self-hosted-setup.md).

## Ricerca per significato

In **Impostazioni**, **Modello**. Trova email, messaggi e note in base all’argomento, non solo alle parole che contengono. Su una Machine ospitata, se ne occupa una piccola IA installata sulla Machine stessa, senza inviare dati altrove. È attiva con almeno 8 GB di memoria. Con 4 GB, attivala usando l’interruttore. Occupa circa mezzo gigabyte, quindi può rallentare una Machine molto impegnata. Se è disattivata, la preparazione di un’attività cerca comunque i messaggi pertinenti, ma in base alle parole.

Sul tuo computer, si trova nel blocco `embeddings` di `config.json`. Riavvia la Machine dopo ogni modifica.

## Su questa Machine

Quando la tua Machine è sul tuo computer, alcune operazioni si svolgono lì, nel terminale:

- Il file delle impostazioni, `config.json`: tutte le impostazioni in un unico posto. Riavvia la Machine dopo ogni modifica.
- `assistant connect`: aggiungi una fonte, come `assistant connect gmail` o `assistant connect outlook`.
- `assistant telegram on` o `off`: messaggi su Telegram. Vedi [Telegram](telegram.md).
- `assistant doctor`: controlla tutto e mostra una correzione per ogni problema.

## I tuoi indirizzi

Tutti gli indirizzi che la tua Machine ha trovato per te: i tuoi account, gli alias Gmail o Outlook, il calendario, i profili Slack e Intercom. Le email e le riunioni provenienti da uno qualsiasi di questi indirizzi vengono considerate tue. **Rimuovi** gli indirizzi che non ti appartengono.

Un indirizzo condiviso, come info@ o un Google Group, non viene mai considerato tuo automaticamente. Se la Machine non è sicura, l’indirizzo compare in **Forse tuoi**. Scegli una delle opzioni:

- **Mio: rispondo solo io**: l’indirizzo viene considerato tuo. Le email inviate lì possono diventare attività.
- **Del team: rispondono anche altri**: l’indirizzo non viene considerato tuo. Le email inviate solo lì non creano attività o bozze per te, ma contribuiscono comunque al Graph del team.
- **Non è mio**: l’indirizzo non verrà considerato tuo.

Scegli in base a chi risponde oggi. Una casella del team come support@ appartiene al team. Un indirizzo come partnerships@ a cui rispondi solo tu è tuo. Cambia impostazione quando iniziano a rispondere anche altre persone.

Puoi cambiare l’impostazione in seguito con **Cambia** sulla riga dell’indirizzo. L’indirizzo che usi per accedere è sempre tuo.

### I domini della tua azienda

I domini dei tuoi indirizzi personali vengono considerati domini della tua azienda. Ne usi anche un altro, per esempio acme.co oltre ad acme.com? Inseriscilo in **I domini della tua azienda** e premi **Aggiungi**.

Le persone con quegli indirizzi vengono considerate colleghe, non clienti: le loro conversazioni non compaiono nel Graph del team e non viene creata un’organizzazione. **Rimuovi** elimina il dominio. Non puoi aggiungere domini di servizi di posta gratuiti come gmail.com.

Un tuo alias Gmail può anche essere usato nel campo **Da** di una bozza, se Gmail conferma che puoi inviare email da quell’indirizzo. Vedi [Gmail](gmail.md#what-it-can-send).
