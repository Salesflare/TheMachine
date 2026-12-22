---
title: Regole di condivisione
area: fleet
summary: Per ogni Fleet e tipo di domanda, cosa può rispondere la tua Machine. Chiedimi prima, Sempre o Mai, e se includere i nomi.
covers:
code: machine/fleet/core.py, dashboard.html
order: 2
keywords: share, sharing, colleagues, teammates, team, what others see, answer for me
translated: c280dbcaca274aa8
---
## Impostale

Decidi cosa comunica la tua Machine alla tua Fleet. Apri la scheda **Fleet** e seleziona **Condivisione**. Per ogni tipo di domanda puoi impostare una regola:

- **Chiedimi prima**: ti mostriamo ogni domanda e decidi tu.
- **Sempre**: la tua Machine risponde da sola.
- **Mai**: la tua Machine rifiuta.
- **Nomi**: decidi se la risposta può indicare chi, per esempio il nome di un ospite, oppure se deve omettere i nomi.

La tua Machine non condivide mai un’intera email né l’argomento delle riunioni. Nella tua Fleet di famiglia, per **Domande** come «Ci sono novità sul tappeto?», puoi scegliere **Chiedimi prima** o **Mai**. **Sempre** si applica a una persona alla volta: vedi [Famiglia](family.md#always-for-one-person). **Diverso per qualcuno? Aggiungi un’eccezione** imposta una regola per una persona.

Le regole si modificano solo nella dashboard, mai tramite un messaggio. Dopo un ripristino che hai scelto di eseguire senza un registro di cui la Machine possa fidarsi, una regola resta su **Chiedimi prima** finché non scegli **Tieni** o **Rimetti** in **Backup**, anche in una Fleet di lavoro.

## In una Fleet di lavoro

In una Fleet di lavoro Standard, per sapere chi conosce una persona, il contesto delle riunioni e chi gestisce le email condivise puoi scegliere solo **Sempre** o **Mai**. Con **Sempre**, la tua Machine risponde usando solo le informazioni che il [Graph del team](team-graph.md) condivide già con il team e indica solo le persone che condivide. Una regola salvata come **Chiedimi prima** funziona come **Sempre**.

Finché il Graph del team non condivide queste informazioni, per sapere chi conosce una persona e per il contesto delle riunioni resta disponibile anche **Chiedimi prima**. Lo stesso vale per una Fleet prudente. Vedi [Fleet](fleet.md#answered-by-itself-in-a-work-fleet).

## La prima volta che qualcuno fa una domanda

Le domande che richiedono il tuo intervento arrivano come attività, con le opzioni **Condividi una volta**, **Condividi sempre**, **Rifiuta** o **Non condividere mai**.
