# Glossary

How The Machine's product terms read in each language. The daily translator (`scripts/translate.py`) sends it with
every request, so a new term goes here, with a form for every language, in the pull request that first uses it.
Every catalog in this folder follows it, and `tests/test_i18n.py` checks that: when an English string uses a term from the **Terms** table, its translation uses one
of the forms listed for that language (any of the forms after the first are inflections the check also accepts). A
capitalized term (Ready, Settings) is the name of a status or a screen and only counts capitalized; a lowercase one
counts in any case. File names (.skill, SKILL.md) don't count, nor does a name spelled like a term (Signal, the app).

**Admin** as the name of a page (`Admin (a page)`) is household paperwork: what was bought, invoices, warranties. Never a
person's role (that is the key `Admin`): Dutch *Administratie*, German *Papierkram*, French *Administratif*, Spanish *Papeleo*,
Italian *Scartoffie*. The other languages are in the last table.

**Take care of this** delegates an outcome. **Ongoing responsibility** means looking after it until the owner stops it.
Keep the invitation short and distinguish it from a goal or a scheduled routine.

**Ready** (a to-do's status, its section, its notifications) means prepared and waiting for the owner, never done:
Dutch *Klaargezet* and *Voor jou klaargezet*, never *Klaar* alone; Spanish and Brazilian Portuguese *Para revisar*, never
*Lista* or *Pronta* alone (they read as finished). *Klaar om ...*, *Lista para ...*, *Pronta para ...* are fine.

**no new to-dos** ends the mail check's one line above the to-dos ("Checked 13 messages at 08:41 · no new to-dos"),
which fits one line on a phone (tests/test_mail_check_dashboard.mjs): the short forms in the Terms table, as *keine
neuen Aufgaben*, *No hay tareas nuevas* and *Nessuna nuova attività* wrap it.

Tone: short UI copy, the way a native product says it, never word for word. Dutch uses *je*, French *vous*, German *du*,
Spanish *tú*, Italian *tu*, Brazilian Portuguese *você*, Russian *вы* (lowercase), Chinese *你* (never 您). Japanese
writes polite *です/ます* and Korean polite *해요체* (요 endings), both without a word for "you" (the subject is left out).
Chinese and Japanese use full-width punctuation (，。：？！) in their own text. No em dashes. Placeholders (`{}`, `{0}`,
`{1}`) stay; reorder with `{0}`, `{1}` when the sentence needs it.

**Try next** (a row at the top of To-dos and its switch in Settings, General) names the one feature The Machine
suggests now and then: a short name meaning "something to try next", never a word for a test or a trial period. Its
row's **Not for me** is a polite no to that one suggestion.

In the filename `Pasted image {}`, translate the name and keep the date and time placeholder.

On a Projects board, `Call: {}` is an already booked meeting, with its day, not an instruction to make a call. `Keep both`
leaves the two suggested projects separate.

A Sheet's **tab** and **cell** (an edit to Google Sheets, "New tab “Q4”", "Cells B2:C3 in “Budget”") are the words
Google Sheets itself uses in that language (Dutch *tabblad* and *cel*, German *Tabellenblatt* and *Zelle*, French
*onglet* and *cellule*), never a browser tab. Cell names like B2 and B2:C3 stay as they are.

Plurals: Chinese, Japanese and Korean have one form (a plural entry is `{"other": ...}`); Russian has four
(`one`, `few`, `many`, `other`, CLDR: 1, 21 задача; 2-4, 22 задачи; 5-20, 25 задач; 1.5 задачи).

## The Machine is "she" (and "he" in Dutch)

One grammatical gender for The Machine, and for an owner's Machine, in each language: the one its word for "machine"
has, so pronouns, articles and agreement never switch within a page. The name itself stays The Machine. Calling
it an assistant follows the same gender (the last part of each rule), and so does The Machine speaking for itself
("I'm stuck": *Je suis bloquée*, *Estoy atascada*, *Sono bloccata*; "by myself": *toute seule*, *sozinha*). The same
table is in the control plane's glossary (cloud/i18n/glossary.md) for the site and the setup pages.

| Language | Gender | Rule |
|---|---|---|
| nl | masculine | hij, hem, zijn: "The Machine leest je mail. Hij stuurt je alleen wat telt." Never ze or haar for it. Assistant: assistent. A skill, a koppeling and a template: de skill (hem), de koppeling (die), het sjabloon. Quotes “…”. Join compounds: WhatsApp-groep, Slack-kanaal, desktopapp. |
| fr | feminine | elle, la, sa, and feminine agreement (prête, connectée): "The Machine lit vos e-mails. Elle ..." Never il. Assistant: une assistante, votre assistante. Quotes « … », apostrophe ’. One person of unknown gender: cette personne, son, never ils or leur. Lines of what was done: A lu une note. |
| de | feminine | sie, ihr, die, deine Machine: "The Machine liest deine Mails. Sie ..." Never er or sein. Assistant: Assistentin, KI-Assistentin. Also for German: Work Fleet, Family Fleet and Team Graph stay names (never Arbeits-Fleet, Familien-Fleet, Team-Graph); team brief is das Team-Briefing; the phone you carry is the Handy (never Telefon or Smartphone); Set aside (a paused review) is Beiseitegelegt, never Zurückgestellt (that is snooze); Ready is Bereit, never fertig; the owner of a record or a Fleet is the Inhaber; counted follow-ups are Nachfassnachrichten; a button or page named in a sentence goes in „…“. Always du; never start a sentence with Sie or Ihre for a person or The Machine (it reads as formal): Die Person. Before a slot with a time or day that may bring its own word, no am or um. Join compounds: Slack-Kanal, WhatsApp-Gruppe. |
| es | feminine | ella, la, su, and feminine agreement (lista, conectada): "tu Machine está lista". Never él. Assistant: una asistente, tu propia asistente. Tú, and vosotros for several. One person of unknown gender: esa persona. Lines of what was done: Leyó una nota. |
| it | feminine | lei, la, sua, and feminine agreement (pronta, collegata): "la tua Machine è pronta". Never lui. Assistant: un’assistente, la tua assistente. The reader and people of unknown gender get neutral wording: Hai effettuato l’accesso, Ti diamo il benvenuto, Serve il tuo intervento, never Sei entrato, Benvenuto, richiede te. AI is IA, except in product names (Google AI Pro). Work Fleet: Fleet di lavoro; Family Fleet: Fleet di famiglia. Quotes “…”, apostrophe ’. One person of unknown gender: la persona. Permissions are infinitives (Leggere i ticket), what was done is Ha letto una nota. |
| pt-BR | feminine | ela, a, sua, dela, da, na, and feminine agreement (pronta, conectada): "sua Machine está pronta". Never ele, o, do, no. Assistant: uma assistente, sua assistente. The name too: da, na, pela The Machine, never de, em, do, no The Machine. Fleet is masculine (o Fleet, Fleet de Trabalho, Fleet da Família); vaga and Network are feminine (paga por, na Network). Write e-mail with a hyphen; follow-up stays follow-up (Fazer follow-up). Quotes “…”. One person of unknown gender: essa pessoa. Lines of what was done: Leu uma nota. Google Calendar is Google Agenda. |
| zh-CN | none | No gender: say The Machine again, or 它 when a pronoun can't be left out. Never 他 or 她. Machine stays Machine, never 机器: your Machine is 你的Machine, also where it starts a sentence or does something (Roles your Machine reads: 你的Machine读到的角色), never The Machine or 你的The Machine. Assistant: 助手. No space between Chinese and a Latin word or number, “” quotes, one … for an ellipsis, menu paths as “设置”>“通知”. Words: thread or conversation 对话 (never 线程 or 讨论串 outside Slack); plan (ChatGPT, ours) 套餐; deal 商机, won 赢单, lost 丢单; Linear issue and Shortcut story 事项; newsletter 新闻邮件; Activity 动态; For you 待你处理; learning 心得 (never 学习心得); setup code 设置码; payment card 银行卡; Sign out 退出登录; pair 配对; account 账号 (a bank account stays 银行账户); share 分享, with 共享 only for a shared thing named as a noun (共享收件箱, 共享连接, 共享看板); tap or click 点击 (never 点按 or 轻点); Team Graph stays Team Graph (never 团队Graph). One other person is 对方, never 他们 or 它们. A button is 点击, its name in “”. Google Calendar is Google日历, Google Docs Google文档. |
| ja | none | No gender or pronoun: say The Machine again or leave the subject out. Assistant: アシスタント. です/ます in sentences; buttons and labels end in a noun or verb, no 。. No space around Latin words. A slot with a day or time takes に or まで, a person さん only when it can be nobody else than a person. Google Calendar is Google カレンダー. |
| ko | none | No gender or pronoun: say The Machine again or leave the subject out. Assistant: 어시스턴트. After a slot whose last sound is unknown: 을(를), 이(가), 은(는), 와(과), (으)로; a person is {}님. A button or page name goes in ‘…’, spoken or quoted words in “…”. 변경 사항, 받은편지함, 휴대폰; an Obsidian note is 노트. |
| ru | feminine | она, её, and feminine agreement (готова, подключена, сама), after машина: "The Machine прочитала почту. Она ...". Never он or его for it. Speaking for itself: "Я застряла". Assistant: ассистентка, ваша ассистентка. An owner's or someone else's Machine is Machine, never The Machine (ваша Machine, Machine коллеги); several are Machine too (ваши Machine), never Machines or машины. Fleet and Graph are masculine: ваш Fleet, рабочий Fleet, семейный Fleet, этот Fleet. A person in a placeholder takes both forms: {} подтвердил(а). A slot is never declined: write around it so it stands in the nominative (Владелец: {}, ждём: {}, кому: {}), and no preposition that needs a case. A count outside a plural entry: Задач: {}, or дн., нед., мин. The owner has no known gender: Отвечено, Отмечено; other AIs are masculine (ваш ИИ). Quotes «…», ё where it belongs. |

`tests/test_i18n.py` checks the forms that are always wrong (a masculine article before Machine or assistant, a
masculine "I" in French, Spanish and Italian); the rest is for the translator to keep.

## Names

Product and brand names stay exactly as they are in every language, and the check requires them verbatim:

The Machine, Machine (an owner's own Machine: "your Machine"), The Machine Network, Network, Graph, Fleet, Telegram,
Gmail, Google, Outlook, Microsoft, Slack, WhatsApp, LinkedIn, Intercom, Zoom, Stripe, GitHub, Salesflare, OpenClaw,
ClawHub, Claude, Claude Code, Codex, ChatGPT, Trello, Shortcut, Granola, Fireflies, Tailscale, GPT-6.2 Sol, Sheets, Slides,
Linear, Notion, Trakkr, Rankshift, GBrain, Zapier, Siri, Gemini, Wear OS, Mac App Store, Microsoft To Do, Todoist, TickTick, Google Tasks, The Machine: Tasks (the browser extension), Signal (the app; a signal is a term below), iMessage.

## Terms

In LinkedIn messages, **Shared post**, **Shared profile**, and **Forwarded message** describe the item a sender included. Keep the item's title in the placeholder.
In the Inbox, **Photo attached**, **Video attached**, and **Voice message attached** describe what came with a LinkedIn message that has no text. Use the same terms as the **Photo**, **Video**, and **Voice message** labels below the message.

**Seen** in a LinkedIn conversation is the short label for a confirmed read by another participant. Use LinkedIn's local wording for that marker.

| English | nl | fr | de | es | it | pt-BR | zh-CN | ja | ko | ru |
|---|---|---|---|---| --- | --- | --- | --- | --- | --- |
| to-do | to-do, to-do's | tâche, tâches | Aufgabe, Aufgaben | tarea, tareas | attività | tarefa, tarefas | 待办 | ToDo | 할 일 | задача, задачи, задачу, задач, задаче, задачей, задачам, задачами, задачах |
| snooze | snooze, snoozen, gesnoozed | mettre en attente, en attente, attente | zurückstellen, zurückzustellen, zurückgestellt, Zurückstellen | posponer, pospuesto, pospuesta, pospón | posticipa, posticipare, posticipata, posticipato, posticipate, posticipati, posticipo, posticipi | adiar, adiada, adiado, adiadas, adiados, adie, adia | 稍后处理, 推迟 | スヌーズ | 미루기, 미루, 미뤄, 미룬, 미룸, 미뤘 | отложить, отложено, отложена, отложен, отложены, отложите, отложенные, отложенных, отложенной, откладывать, отложи |
| hand off | overdragen, overdracht, draag over | transférer, transfert, transférez | übergeben, Übergabe, übergib | pasar, traspaso, pasa | passa, passare, passala, passalo, passaggio | passar, passe, repasse, repassar | 转交 | 引き継ぎ, 引き継ぐ, 引き継い, 引き継が | 넘기기, 넘기, 넘겨, 넘긴, 인계 | передать, передача, передайте, передачи, передачу, передано, передала, передаст, передавайте, передаче, передачей |
| handoff | overdracht, overdragen | transfert, transférer | Übergabe, übergeben | traspaso, pasar | passaggio, passare, passaggi | repasse, passar | 转交 | 引き継ぎ | 인계, 넘기기 | передача, передачи, передачу, передать, передаче, передачей |
| Ready | Klaargezet, klaar | Prêt, Prête, Prêts | Bereit | Para revisar, Listo, Lista, Listos | Pronto, Pronta, Pronti, Pronte | Para revisar, Pronto, Pronta, Prontos, Prontas | 已备好, 备好 | 準備完了, 準備済み, 準備でき | 준비됨, 준비 완료, 준비되 | Подготовлено, Подготовлена, Подготовлен, Подготовлены, Готово к, Готова к, Готовы к |
| To decide | Te beslissen | À décider | Zu entscheiden | Por decidir | Da decidere | A decidir | 待决定 | 判断待ち | 결정 필요 | Решить |
| Send later | Later versturen, later verstuurd | Envoyer plus tard | Später senden | Enviar más tarde | Invia più tardi | Enviar mais tarde | 稍后发送 | 後で送信 | 나중에 보내기 | Отправить позже |
| Not needed | Niet nodig | Pas nécessaire | Nicht nötig | No hace falta | Non serve | Não precisa | 不需要 | 不要 | 필요 없음 | Не нужно |
| signal | signaal, signalen | signal, signaux | Signal, Signale | señal, señales | segnale, segnali | sinal, sinais | 信号 | シグナル | 신호 | сигнал, сигналы, сигнала, сигналов, сигналу, сигналам, сигналами, сигналах, сигнале, сигналом |
| reaction | reactie, reacties | réaction, réactions | Reaktion, Reaktionen | reacción, reacciones | reazione, reazioni | reação, reações | 回应, 表情回应 | リアクション | 반응 | реакция, реакции, реакцию, реакций, реакцией |
| draft | concept, concepten | brouillon, brouillons | Entwurf, Entwürfe | borrador, borradores | bozza, bozze | rascunho, rascunhos | 草稿 | 下書き | 초안 | черновик, черновики, черновика, черновиков, черновику, черновике, черновиком, черновикам, черновиками, черновиках |
| skill | skill, skills | compétence, compétences | Skill, Skills | habilidad, habilidades | skill | habilidade, habilidades | 技能 | スキル | 스킬 | навык, навыки, навыка, навыков, навыку, навыке, навыком, навыкам, навыками, навыках |
| Connections | Koppelingen | Connexions | Verbindungen | Conexiones | Connessioni | Conexões | 连接 | 接続 | 연결 | Подключения |
| Settings | Instellingen | Paramètres | Einstellungen | Ajustes | Impostazioni | Configurações | 设置 | 設定 | 설정 | Настройки |
| Suggestions | Suggesties | Suggestions | Vorschläge | Sugerencias | Suggerimenti | Sugestões | 建议 | 提案 | 제안 | Предложения |
| saved sign-in | opgeslagen login, opgeslagen logins | identifiant enregistré, identifiants enregistrés | gespeicherte Anmeldung, gespeicherte Anmeldungen, gespeicherten Anmeldungen | inicio de sesión guardado, inicios de sesión guardados | accesso salvato, accessi salvati | login salvo, logins salvos | 已保存的登录, 保存的登录 | 保存済みのログイン, 保存したログイン | 저장된 로그인 | сохранённый вход, сохранённые входы, сохранённого входа, сохранённых входов, сохранённым входом, сохраненный вход, сохраненные входы |
| work hours | werkuren | heures de travail | Arbeitszeiten | horario laboral | orario di lavoro | horário de trabalho | 工作时间 | 勤務時間 | 근무 시간 | рабочие часы, рабочих часов, рабочее время, рабочего времени, рабочим часам |
| digest | overzicht | récap | Zusammenfassung | resumen | riepilogo | resumo | 摘要 | ダイジェスト | 요약 | дайджест, дайджеста, дайджесты, дайджесте, дайджестом |
| promise | belofte, beloftes, beloofd | promesse, promesses, promis | Versprechen, versprochen | promesa, promesas, prometido, prometiste, prometió, prometieron | promessa, promesse, promesso, promessi | promessa, promessas, prometeu, prometido, prometi, prometeram | 承诺 | 約束 | 약속 | обещание, обещания, обещаний, обещанию, обещанием, обещаниях, обещаниям, обещал, обещала, обещали, обещано, обещании |
| goal | doel, doelen | objectif, objectifs | Ziel, Ziele | objetivo, objetivos | obiettivo, obiettivi | objetivo, objetivos, meta, metas | 目标 | 目標 | 목표 | цель, цели, целей, целью, целям, целях |
| learning | inzicht, inzichten, Leren | apprentissage, apprentissages | Erkenntnis, Erkenntnisse, Lernen | aprendizaje, aprendizajes | apprendimento, apprendimenti | aprendizado, aprendizados | 心得, 学习 | 学び, 学習 | 배운 점, 학습 | вывод, выводы, выводов, вывода, выводом, выводам, Обучение, обучения |
| error report | foutrapport, foutrapporten | rapport d’erreur, rapports d’erreur | Fehlerbericht, Fehlerberichte | informe de errores, informes de errores | segnalazione di errore, segnalazioni di errore | relatório de erro, relatórios de erro | 错误报告 | エラーレポート | 오류 보고서 | отчёт об ошибке, отчёты об ошибках, отчёта об ошибке, отчётов об ошибках, отчёт об ошибках, отчет об ошибке |
| routine | routine, routines | routine, routines | Routine, Routinen | rutina, rutinas | routine | rotina, rotinas | 例行程序 | ルーティン | 루틴 | сценарий, сценарии, сценария, сценариев, сценарию, сценарием, сценариям, сценариями, сценариях, сценарии |
| What changed? | Wat is er veranderd? | Qu’est-ce qui a changé ? | Was hat sich geändert? | ¿Qué cambió? | Cos’è cambiato? | O que mudou? | 有什么变化？ | 何が変わった？ | 무엇이 바뀌었나요? | Что изменилось? |
| Connect the dots | Verbanden leggen | Relier les points | Punkte verbinden | Atar cabos | Unire i puntini | Ligar os pontos | 串联线索 | 点と点をつなぐ | 점 잇기 | Связать точки |
| Stay in touch | Contact houden | Garder le contact | In Kontakt bleiben | Mantenerse en contacto | Restare in contatto | Manter contato | 保持联系 | 連絡を保つ | 연락 유지 | Оставаться на связи, Остаться на связи |
| Work Fleet | Werk-Fleet | Fleet Travail, Fleets Travail | Work Fleet | Fleet de trabajo, Fleets de trabajo | Fleet di lavoro | Fleet de Trabalho, Fleets de Trabalho | 工作Fleet | Work Fleet | 업무 Fleet | рабочий Fleet, рабочего Fleet, рабочем Fleet, рабочему Fleet, рабочим Fleet, рабочие Fleet, рабочих Fleet |
| Family Fleet | Familie-Fleet | Fleet Famille, Fleets Famille | Family Fleet | Fleet familiar, Fleets familiares | Fleet di famiglia | Fleet da Família, Fleets da Família | 家庭Fleet | 家族Fleet | 가족 Fleet | семейный Fleet, семейного Fleet, семейном Fleet, семейному Fleet, семейным Fleet, семейные Fleet, семейных Fleet |
| team Graph | Team-Graph | Graph d’équipe, Graph de l’équipe | Team Graph | Graph del equipo | Graph del team | Graph da equipe | Team Graph | チームのGraph | 팀 Graph | Graph команды |
| no new to-dos | geen nieuwe to-do's | aucune nouvelle tâche | keine neue Aufgabe | sin tareas nuevas | niente attività nuove | nenhuma tarefa nova | 没有新的待办 | 新しいToDoなし | 새 할 일 없음 | нет новых задач |

## Exceptions

English strings the check skips, with why:

- `Claude sends its result back through The Machine connector. Add it once in claude.ai, Settings, Connectors, Add custom connector:` names claude.ai's own menus, which read in English.
- `kind is fact (true about the world), draft (how a kind of task is done) or voice (how the owner writes on one channel, with channel)` is read by the model, which takes draft as a literal value.
- `when is "now", "digest" or a date/time like 2026-10-12 or 2026-10-12T09:00` is read by the model, which takes digest as a literal value.
- `Zoom in` is the browser viewer's zoom button, not the Zoom app.
- `Zoom out` is the browser viewer's zoom button, not the Zoom app.
- `Settings file` is a configuration file, not the Settings screen.
- `kind is fact (true about the world), draft (how a kind of task is done) or voice (how the owner writes on one channel, with channel)` names a tool's literal values, which stay in English.
- `when is "now", "digest" or a date/time like 2026-10-12 or 2026-10-12T09:00` names a tool's literal values, which stay in English.

## What a key means

For a key that could be read two ways. `scripts/translate.py` sends the row as the key's meaning, in every
language, a new one too, and refuses a word before the kind when the kind comes first ("Von {} an {}").

| Key | Meaning |
|---|---|
| `Title` | What an event, an issue or a page is called (German "Titel", Dutch "Titel", Spanish "Título", Portuguese "Título"). Never a person's job: that is the key `Job title`. |
| `Phone (a device)` | The owner's phone as the place a notification goes to, beside Desktop and Email. Never a phone number: that is the key `Phone`. |
| `Store (a shop)` | The web shop a product is bought in, on a reorder. Never the verb. |
| `Shop (a seller)` | Who sold a parcel, on a delivery in Admin. Never Shopify's app Shop. |
| `In: {} (a conversation)` | The conversation or folder a document was found in. `In: {}` says who takes part in a Fleet. |
| `Thinking` | The Machine is thinking right now, a status while it prepares. `Thinking (a level)` is the setting. |
| `Thinking (an emoji)` | The name of the 🤔 emoji, read aloud by a screen reader. |
| `Undo merge` | Takes apart two notes in Learning that were put together. |
| `Undo merge (a fix)` | Takes a merged code change (a pull request) out again, the way Git says it. |
| `Merged` | A code change (a pull request) was merged. For two to-dos put together the key is `Merged.`, with a full stop. |
| `Resets at {}.` | When a usage limit starts again, with a clock time ("5:30 PM"). `Resets {}.` has a day, a date or a day and time, without a preposition of its own. |
| `Using Included AI until your {} limit resets at {}.` | The second placeholder is a clock time. In the key without "at" it is a day or a date. |
| `{} group` | The placeholder is always an app's name, like WhatsApp or Slack, never a number: a group in that app (German "WhatsApp-Gruppe", French "Groupe WhatsApp"). |
| `{} channel` | The placeholder is always an app's name, like WhatsApp or Slack, never a number: a channel in that app (German "Slack-Kanal", French "Canal Slack"). |
| `{} chat` | The placeholder is always an app's name, like WhatsApp or Slack, never a number: a chat in that app (German "WhatsApp-Chat", French "Discussion WhatsApp"). |
| `by {} (a day)` | The placeholder is a day, like "3 Jan": pick the parcel up no later than that day (German "bis {}", Japanese "{}まで"). Never who did it: that is the key `by {}`. |
| `Order number` | The number a shop gave an order. |
| `Number (a reference)` | A customer or contract number, as it stands on a bill (German "Nummer"). Never a numeral or how many. |
| `Online lookup` | Where a detail about a person comes from: it was looked up online. |
| `Low thinking` | How long the model thinks before it answers, shown under a chat's message box with no label beside it. In Dutch the label comes with it: "Denktijd: kort", and so for the other levels (geen, heel kort, kort, gemiddeld, lang, heel lang, aanpasbaar, maximaal, ultra). |
| `Low thinking (a level)` | The same level under the label Thinking. In Dutch only the level: "Kort", and so for the others. |
| `Pick a key` | The empty choice in LinkedIn welcome’s Adds people picker. A key is the credential made in Settings, Apps, under Add a key. |
| `{} with Read & edit.` | The placeholder is the linked action Add a key. Read & edit is the name of the access level in Settings, Apps. |
| `Use {} for their first name.` | A hint above the three LinkedIn welcome text boxes. The placeholder is the literal token `{first_name}`, which the writer can use in any box. |
| `{} to {} (a message)` | Where a to-do came from: a message the owner sent. The first placeholder is the kind of message (WhatsApp, Email, Slack, Linear issue), never a person or a place. The second is who it went to: a person, a company, a channel or a group chat, its name as written, so nothing around it may need inflecting it or may fit a person only. "WhatsApp to Anna", "Email to Acme", "Slack to #general": a WhatsApp message addressed to Anna. Never "from {} to {}" and never as if the kind sends something. It must read clearly different from "{} from {}". |
| `{} from {} (a source)` | Where a to-do came from: a message the owner got. The first placeholder is the kind of message (WhatsApp, Email, Android notification, notes), never a person or a place. The second is who sent it, or where it was said: a person, a company, an app, a channel or a meeting, its name as written, so nothing around it may need inflecting it or may fit a person only. "WhatsApp from Anna", "Android notification from WhatsApp", "Slack from #general". |
| `Android notification` | One notification an app on the owner's Android phone showed, which The Machine reads, as the first placeholder of "{} from {}" ("Android notification from WhatsApp"). The singular of "Android notifications". |
| `Phone notification. Full message to follow.` | Below a temporary message preview in a conversation. The phone showed this preview; the connected service will supply the full message once it is read. This is an Android notification, not a push from The Machine. |
| `Read the to-dos` | A line in Settings, Activity: a connected AI (ChatGPT, Claude) read the owner's to-dos. What it did, in the past tense like "Searched messages" beside it, never a command or an infinitive. |
| `Read a to-do` | A line in Settings, Activity: a connected AI read one to-do. Past tense, never a command or an infinitive. |
| `Read the promises` | A line in Settings, Activity: a connected AI read the owner's promises. Past tense, never a command or an infinitive. |
| `Waiting for Get data. Check the command and its folder in Advanced: script steps.` | Get data is the name of a script step on a routine. Use its button label. |
| `Waiting for Check. Check the command in Advanced: script steps.` | The first Check is the name of a script step on a routine. Use its button label. |
| `Read the routines` | A line in Settings, Activity: a connected AI read the owner's routines. Past tense, never a command or an infinitive. |
| `Read the calendar` | A line in Settings, Activity: a connected AI read the owner's events from their calendars. Past tense, never a command or an infinitive. |
| `Read a Graph record` | A line in Settings, Activity: a connected AI read one person's or organization's page in the Graph. Past tense, never a command or an infinitive. |
| `Read the team briefs` | A line in Settings, Activity: a connected AI read the Work Fleet's team briefs. Past tense, never a command or an infinitive. |
| `Read a note` | A line in Settings, Activity: a connected AI read one of the owner's Obsidian notes. Past tense, never a command or an infinitive. |
| `Listed skills` | A line in Settings, Activity: a connected AI listed the owner's available skills. Past tense, never a command or an infinitive. |
| `Read a skill` | A line in Settings, Activity: a connected AI read the steps of one skill. Past tense, never a command or an infinitive. |
| `Read a thread` | A line in Settings, Activity: a connected AI read one email thread or chat. Past tense, never a command or an infinitive. |
| `Read the brief` | A line in Settings, Activity: a connected AI read The Machine's short briefing on the owner (who they are, their rules, what changed). Past tense, never a command or an infinitive. A briefing, never a letter (Dutch *briefing*, not *brief*). |
| `Here is your brief.` | The first sentence of the daily brief a voice assistant reads aloud to the owner. A briefing, never a letter (Dutch *briefing*, not *brief*). Spoken, so plain and short. |
| `At {}, {}.` | A sentence of the brief a voice assistant reads aloud: a meeting's start time (like 10:00), then its title as written. Spoken, so plain and short. |
| `Asked why no to-do` | A line in Settings, Activity: a connected AI asked why no to-do came of a message or thread. Past tense, never a command or an infinitive. |
| `Read the LinkedIn sequences` | A line in Settings, Activity: a connected AI read the owner's LinkedIn sequences (their names and steps). Past tense, never a command or an infinitive. |
| `Read the connections` | A line in Settings, Activity: a connected AI read which sources (Gmail, Slack) The Machine reads and how each is doing. Past tense, never a command or an infinitive. |
| `Read the learnings` | A line in Settings, Activity: a connected AI read what Learning has (the owner's rules, facts and voice). Past tense, never a command or an infinitive. |
| `Phone notifications` | The notifications The Machine itself sends to the owner's phone (a setting, on or off). Never the ones other apps show on it: those are "Android notifications". |
| `Desktop` | A kind of device: the owner's computers (the desktop app, or a computer's browser), as a column head in Settings, Notifications beside "Phone". Short, one word where the language allows. Never a desktop background or a desk. |
| `What {} brought in goes from your Machine:` | Delete data's question, above a list. {} is a connected account (an email address, or a name like Slack); what it brought in is the messages The Machine read there. "Goes" means it is deleted. |
| `What search and people’s pages know only from it` | The last line of that list, after messages and to-dos: what Search and the pages about people say because of this account alone. It is deleted too. |
| `Restoring an older backup takes it out again, once tonight’s backup is made.` | After Delete data: someone who later puts back a backup from before does not get the deleted data back, as it is deleted again then. That works from tonight’s backup on. "It" is the deleted data, never the backup. |
| `Connect it again and it reads the last days again.` | After Delete data: if the owner connects the same account again, The Machine reads its messages of the last days again. A fact, not an instruction. |
| `What this said came from data you deleted.` | Stands in place of a to-do’s text that was removed because it was written from messages the owner deleted. "This" is the to-do’s own text. |
| `{} things learned from those` | A line in Delete data’s list, below its messages and to-dos: what The Machine learned from those messages and to-dos. |
| `{} to-dos made only from it, with their drafts and files` | A line in Delete data’s list: "it" is the connected account named above the list. |

## Buttons and calls to action

Buttons: a button, link, menu item, tab, chip or status label is what a native app in that language would print there,
never the English verb carried over. The test: would a native speaker say it? "Get the phone app" takes the verb that
language's own apps use for it, not its word for "get", "obtain" or "fetch"; "Get help" asks for help. A section label
("For you") is the label a native app gives that section. Machine stays Machine and The Machine stays The Machine
(never machine, máquina, 机器); an owner's Machine is "your Machine" in the language's own way (je Machine, 내 Machine),
never The Machine. The table gives each language's verbs for starting and trying, and the literal ones to avoid.
`scripts/translate.py` sends this paragraph and the language's row with every request. The control plane's glossary
(cloud/i18n/glossary.md) has the same section for the site.

| Language | Rule |
|---|---|
| nl | Start: Start je Machine, Aan de slag. Try: Probeer, Bekijk. Never Haal je, Krijg, Verkrijg on a button or for a feature ("Ontvang je to-do's", not "Krijg je to-do's"). Buttons are an infinitive (Opslaan, Hulp vragen) or a short je-imperative. The same word in buttons and in the text that names them: Send is Versturen (verstuurd), never Verzenden; Connect a source or account is Koppelen (Opnieuw koppelen, gekoppeld), verbinden only for a network, device or people; Sign in is Inloggen and a sign-in is een login, never aanmelden (that is unsubscribing); Accept is Accepteren; Mark done is Als gedaan markeren; your setup page is je installatiepagina. A meeting is een meeting (meetingnotities), a calendar item may be een afspraak, never vergadering. Dutch that reads well in both the Netherlands and Belgium: no Belgian-only words (gsm, aanvaarden, ingeven, nadien, opzoekwerk, overschrijving, 24 u, Goeiemorgen) or Netherlands-only ones (bonnetje, mobieltje, hoor, nou); a receipt is een ontvangstbewijs. |
| fr | Start: Lancer votre Machine, Commencer. Try: Essayer, Découvrir. Never Obtenir for an app, a sign-up or help (Contacter le support, Télécharger l’app). Buttons are an infinitive (Enregistrer, Essayer). Always vous, never tu (only a prompt the owner types to the AI may use tu). Connect is Connecter (a connection); Sign in is Se connecter (an account). Calendar is Agenda (Google Agenda). Upload and Import are Importer. Mark done is Marquer comme fait; On / Off is Activé / Désactivé. Weekly recap is Récap hebdo; teammate is collègue; Work / Family Fleet is Fleet Travail / Fleet Famille; Team Graph is Graph d’équipe; QR code stays QR code. Write 8 h and 12 000, Mo and Go, Ctrl+Entrée and Maj+Entrée, 20 $ (amount, space, symbol). |
| de | Start: Hol dir deine Machine, Loslegen. Try: Ausprobieren, Ansehen. Never Bekommen or Erhalten on a button (Hilfe holen, Support kontaktieren). Buttons are an infinitive or a short du-imperative. |
| es | Start: Consigue tu Machine, Empieza. Try: Prueba, Descubre. Never Obtener on a button (Pedir ayuda, Descargar la app). Spanish from Spain: ordenador (never computadora or equipo), móvil, vosotros for a group (never ustedes), presupuesto (never cotización). Email is correo (never email); an OK that approves is visto bueno. Fleet is masculine: el Fleet, tu Fleet de trabajo, el Fleet familiar (never Work Fleet or Family Fleet in English); the Network is la Network; Team Graph is Graph del equipo. A bold label in a help article is copied exactly from the app catalog. |
| it | Start: Attiva la tua Machine, Inizia. Try: Prova, Scopri. Never Prendi or Ottieni on a button (Chiedi aiuto, Scarica l’app). |
| pt-BR | Start: Quero minha Machine, Começar. Try: Experimente, Conheça. Never Obter or Pegue on a button (Pedir ajuda, Baixar o app). |
| zh-CN | Start: 开通你的Machine, 开始使用. Try: 试用, 查看. Never 获取 for an app or a sign-up (获取验证码 for a code is fine; 下载手机应用 for the app). Labels are short: 查看, not 查看它们. |
| ja | Start: Machineを始める, 始める. Try: 試す, 見る. Never 入手 or 取得 for an app or a sign-up (アプリをダウンロード). No あなた and no それら: 確認する, not それらを見る. An owner's Machine is Machine (自分のMachine when it needs a word), never The Machine. One word each time: ログイン, チームメンバー, 友達, オーナー, 人物 (people), ブラウザー, フォルダー, コンピューター (never パソコン), ホスティング版 / セルフホスト版 Machine, 標準 / 大容量 (Machine sizes), 撤回 (withdrawal), 出口ノード. No space between `{}` and a particle ({}件, {}に). Quote a button or screen name with 「」 (「送信」を押す). |
| ko | Start: Machine 시작하기, 시작하기. Try: 사용해 보기, 보기. Never 받기 for an app or a sign-up (앱 다운로드). An owner's Machine is 내 Machine, never The Machine; "you(r)" is 나/내, never 본인, 사용자 or 당신; "we" is 저희, never 우리. Always 해요체, never 합니다. Words: Learning 배운 점, note 메모, meeting 회의, transcript 녹취록, calendar 캘린더, workspace 워크스페이스, teammate 팀원, pause 일시 중지, paste 붙여 넣어요, seat 시트, Work/Family Fleet 업무/가족 Fleet, Standard 표준, Signal (the app) Signal. Particles follow the sound: Fleet을, Signal을, `S`를. |
| ru | Start: Создать свою Machine, Начать. Try: Попробовать, Посмотреть. Never Получить for an app or a sign-up (Скачать приложение). Buttons are an infinitive (Начать, Сохранить). |

## Not checked, but use these

The user-facing name is *to-do* (decided 2026-10-26): Dutch keeps "to-do", the others use their own word, the same one every time.

For **Record meeting** on Android, match the native screen's label: Meeting opnemen (nl), Enregistrer la réunion (fr),
Meeting aufnehmen (de), Grabar reunión (es), Registra riunione (it), Gravar reunião (pt-BR), 录制会议 (zh-CN),
会議を録音 (ja), 회의 녹음 (ko), Записать встречу (ru).

Keep the Shop and Shop Pay brand names in English in every language.

**Full Disk Access** is the macOS setting by its name in that language's macOS: Volledige schijftoegang (nl), Accès complet au disque (fr), Festplattenvollzugriff (de), Acceso total al disco (es), Accesso completo al disco (it), Acesso Total ao Disco (pt-BR), 完全磁盘访问权限 (zh-CN), フルディスクアクセス (ja), 전체 디스크 접근 권한 (ko), Полный доступ к диску (ru). **Privacy & Security** and **System Settings** likewise.

In the AI wait lines ("{} is overloaded right now" and "{} isn’t responding right now"), the slot is a provider's
brand name or the translated "The AI service". Keep the wording natural for either subject.

**For you** is the one list of open to-dos that wait on the owner (it replaced Ready for you and To decide). Each one's chip says **Prepared**, **Needs you** or **Preparing…** (there is no Preparing list any more, so a to-do never moves while it prepares), and the help pages use the same words: For you is Voor jou, Pour vous, Für dich, Para ti, Per te, Para você; Prepared is Klaargezet, Préparée, Vorbereitet, Preparada, Preparata, Preparada; Needs you is Wacht op jou, Vous attend, Braucht dich, Te necesita, Serve il tuo intervento, Precisa de você. In zh-CN, ja, ko, ru: For you is 待你处理, 確認待ち, 내 확인, Для вас; Prepared is 已备好, 準備済み, 준비됨, Подготовлено; Needs you is 需要你, 対応が必要, 확인 필요, Ждёт вас; Preparing… is 准备中…, 準備中…, 준비 중…, Готовится….

For the WhatsApp check marks, **Sent**, **Delivered**, and **Read** are past participles. Delivered means the message reached the recipient's device: Bezorgd (nl), Distribué (fr), Zugestellt (de), Entregado (es), Consegnato (it), Entregue (pt-BR), 已送达 (zh-CN), 配信済み (ja), 전달됨 (ko), Доставлено (ru).

**Draft ready** is a status in The Machine: Tasks: a draft is ready to review, and nothing has been sent. It is Concept klaar, Brouillon prêt, Entwurf bereit, Borrador listo, Bozza pronta, Rascunho pronto; in zh-CN, ja, ko, ru: 草稿已备好, 下書き準備完了, 초안 준비됨, Черновик готов. **Needs your answer** is a to-do with a question to answer: Wacht op je antwoord, Attend votre réponse, Braucht deine Antwort, Espera tu respuesta, Aspetta la tua risposta, Aguarda sua resposta; in zh-CN, ja, ko, ru: 等你回答, 回答待ち, 답변 필요, Ждёт вашего ответа.

The sidebar pages (renamed 2026-11-01): Suggestions is now *To-dos* (the plural of to-do, as above), Feedback is now *Learning* (the page; in nl and de "Leren" and "Lernen", while one learning stays inzicht and Erkenntnis), and the Events search is *Messages*. Learning: Leren, Apprentissage, Lernen, Aprendizaje, Apprendimento, Aprendizado. Messages: Berichten, Messages, Nachrichten, Mensajes, Messaggi, Mensagens. In zh-CN, ja, ko, ru: To-dos is 待办, ToDo, 할 일, Задачи; Learning is 心得, 学び, 배운 점, Обучение; Messages is 消息, メッセージ, 메시지, Сообщения.

*Send when I say so* is a Connected AIs permission. It applies to ready email drafts only, after the owner explicitly asks in the chat. Suggested labels in nl, fr, de, es, it, pt: Versturen als ik het vraag; Envoyer à ma demande; Senden, wenn ich es sage; Enviar cuando yo lo diga; Invia quando lo chiedo; Enviar quando eu pedir. In zh-CN, ja, ko, ru: 按我的指示发送; 私が頼んだときに送信; 내가 요청하면 보내기; Отправлять по моей просьбе.

The Inbox chip *To do* means the conversation still needs an action from the owner: Te doen, À faire, Zu tun, Por hacer, Da fare, A fazer, 待办, 要対応, 할 일, К выполнению. *Waiting* means the next step is with someone else: In afwachting, En attente, Wartet, En espera, In attesa, Aguardando, 等待对方, 返答待ち, 응답 대기, Ожидание.

**Open in Inbox** opens the conversation in The Machine's own **Inbox**. Use the same name as the sidebar's **Inbox** in each language, never a source app’s inbox.

**Search conversations** is the Inbox's own search. **Conversations** groups matches by name or subject; **Messages** groups conversations by matching message text. **Search everywhere** clears the channel and Work or Personal filters, within the Inbox.

| English | nl | fr | de | es | it | pt-BR | zh-CN | ja | ko | ru |
|---|---|---|---|---| --- | --- | --- | --- | --- | --- |
| Done (a to-do) | Gedaan | Fait | Erledigt | Hecho | Fatto | Feito | 已完成 | 完了 | 완료 | Готово |
| Due (a to-do's date) | Deadline (never "Te doen": that means to do) | Échéance | Fällig | Vence | Scadenza | Vence, Prazo | 截止 | 期限 | 마감 | Срок |
| Do it | Doe het | Faire | Ausführen | Hazlo | Fallo | Fazer | 执行 | 実行 | 실행 | Выполнить |
| Ask for changes (one name for redoing a to-do, with or without a draft; never "Change how" or "Change") | Wijzigingen vragen | Demander des modifications | Änderungen anfragen | Pedir cambios | Chiedi modifiche | Pedir mudanças | 要求修改 | 修正を依頼 | 수정 요청 | Попросить изменить |
| Other approach (an optional second message draft) | Andere aanpak | Autre approche | Anderer Ansatz | Otro enfoque | Altro approccio | Outra abordagem | 另一种方式 | 別のアプローチ | 다른 접근 방식 | Другой подход |
| Not happening (a promise the owner lets go of; was Drop, which read like Mark done) | Gaat niet door | N’aura pas lieu | Findet nicht statt | No va a pasar | Non succederà | Não vai acontecer | 不会发生 | 実現しない | 진행 안 함 | Не состоится |
| Drop to attach (release the files you are dragging to attach them to the reply) | Laat los om toe te voegen | Déposez pour joindre | Zum Anhängen ablegen | Suelta para adjuntar | Rilascia per allegare | Solte para anexar | 松开以添加附件 | ドロップして添付 | 놓아서 첨부 | Отпустите, чтобы прикрепить |
| Nudge (a short follow-up on someone else's promise) | Herinneren | Relancer | Erinnern | Recordar | Sollecita | Lembrar | 提醒 | リマインド | 알림 보내기 | Напомнить |
| Dismiss (a tip or suggestion The Machine raised, never a to-do: that is Not needed) | Afwijzen | Écarter | Verwerfen | Descartar | Scarta | Descartar | 忽略 | 却下 | 무시 | Отклонить |
| task (when it means a to-do: "All tasks", "View task") | to-do, To-do's | tâche, Tâches | Aufgabe, Aufgaben | tarea, Tareas | attività, Attività | tarefa, Tarefas | 待办, 待办 | ToDo, ToDo | 할 일, 할 일 | задача, Задачи |
| task (an agent's job: "your agent can use it in any task") | taak | tâche | Aufgabe | tarea | compito | tarefa | 任务 | タスク | 작업 | задание |
| task page (the shared page for someone outside) | taakpagina | page de tâche | Aufgabenseite | página de tarea | pagina attività | página de tarefa | 待办页面 | ToDoページ | 할 일 페이지 | страница задачи |
| Close / Regular / Occasional / Faint (closeness) | Hecht / Regelmatig / Af en toe / Zwak | Proche / Régulier / Occasionnel / Faible | Eng / Regelmäßig / Gelegentlich / Schwach | Cercano / Habitual / Ocasional / Débil | Stretto / Regolare / Occasionale / Debole | Próximo / Regular / Ocasional / Fraco | 密切 / 常联系 / 偶尔 / 疏远 | 親しい / 定期的 / ときどき / 疎遠 | 가까움 / 정기적 / 가끔 / 드묾 | Близкий / Регулярный / Изредка / Слабый |
| Only about (a sharing limit) | Alleen over | Seulement à propos de | Nur über | Solo sobre | Solo su | Só sobre | 仅关于 | 次のみ | 다음만 | Только о |
| Previous / Next (week, month, days) | one whole string per step ("Vorige week"), never "Previous {}": the word agrees with the noun | | | | | |  |  |  |  |
| Work (an area) | Werk | Travail | Arbeit | Trabajo | Lavoro | Trabalho | 工作 | 仕事 | 업무 | Работа |
| Personal (an area) | Privé | Perso | Privat | Personal | Personale | Pessoal | 个人 | 個人 | 개인 | Личное |
| People | Personen | Personnes | Personen | Personas | Persone | Pessoas | 人员 | 人物 | 사람 | Люди |
| Organizations | Organisaties | Organisations | Organisationen | Organizaciones | Organizzazioni | Organizações | 组织 | 組織 | 조직 | Организации |
| Projects | Projecten | Projets | Projekte | Proyectos | Progetti | Projetos | 项目 | プロジェクト | 프로젝트 | Проекты |
| Admin (a page: what you bought, its papers and returns; never a role) | Administratie | Administratif | Papierkram | Papeleo | Scartoffie | Papelada | 购买管理 | 購入管理 | 구매 관리 | Покупки |
| plan (what you agreed in a chat to do on a day: "Plans from your chats"; never a subscription) | afspraak | rendez-vous | Verabredung | plan | appuntamento, impegno | compromisso | 安排 | 予定 | 약속 | план |
| Can be returned (a purchase you can still return to the shop; never going back a screen) | Kan nog terug | Retour possible | Rückgabe möglich | Se puede devolver | Si può restituire | Dá para devolver | 可退货 | 返品できます | 반품 가능 | Можно вернуть |
| Note (a page of its own in the Graph, next to People; not meeting notes or the Notes field on a record) | Notitie, Notities | Note, Notes | Notiz, Notizen | Nota, Notas | Nota, Note | Nota, Notas | 笔记 | メモ | 메모 | Заметка, Заметки |
| Linked from (the notes that link to a page) | Gelinkt vanuit | Lié depuis | Verlinkt von | Enlazado desde | Collegato da | Vinculado de | 链接自 | リンク元 | 링크한 곳 | Ссылаются |
| Trip (a dated note The Machine fills in from booking mail) | Reis, Reizen | Voyage, Voyages | Reise, Reisen | Viaje, Viajes | Viaggio, Viaggi | Viagem, Viagens | 行程 | 旅行 | 여행 | Поездка, Поездки |
| Event (a dated note The Machine fills in from ticket mail: a concert, a match, a conference; not a calendar event) | Evenement, Evenementen | Événement, Événements | Veranstaltung, Veranstaltungen | Evento, Eventos | Evento, Eventi | Evento, Eventos | 活动 | イベント | 이벤트 | Мероприятие, Мероприятия |
| Home (the notes about the owner's own home: its bills, appliances and upkeep; not the app's home page) | Thuis | Maison | Zuhause | Hogar | Casa | Casa | 家 | 自宅 | 집 | Дом |
| Health (the notes about the owner's own health: appointments, doctors, medicines) | Gezondheid | Santé | Gesundheit | Salud | Salute | Saúde | 健康 | 健康 | 건강 | Здоровье |
| Kids (the notes about the owner's children: their school, activities and care) | Kinderen | Enfants | Kinder | Hijos | Figli | Filhos | 孩子 | 子ども | 아이 | Дети |
| board | bord | tableau | Board | tablero | bacheca | quadro | 看板 | ボード | 보드 | доска |
| chat | chat | chat | Chat | chat | chat | chat | 聊天 | チャット | 채팅 | чат |
| Reply in thread (Slack) | Reageren in thread | Répondre dans le fil | Im Thread antworten | Responder en el hilo | Rispondi nella conversazione | Responder na conversa | 在线程中回复 | スレッドで返信 | 스레드에서 답장 | Ответить в треде |
| Careful (a security level) | Voorzichtig | Prudent | Vorsichtig | Prudente | Prudente | Cuidadoso | 谨慎 | 慎重 | 신중 | Осторожно |
| Standard (a security level) | Standaard | Standard | Standard | Estándar | Standard | Padrão | 标准 | 標準 | 표준 | Стандарт |
| Fleet rules | Fleet-regels | règles Fleet | Fleet-Regeln | reglas de Fleet | regole Fleet | regras do Fleet | Fleet规则 | Fleetのルール | Fleet 규칙 | правила Fleet |
| sign in | inloggen | se connecter | anmelden | iniciar sesión | accedi | entrar | 登录 | ログイン | 로그인 | войти |
| sign out | uitloggen | se déconnecter | abmelden | cerrar sesión | esci | sair | 退出登录 | ログアウト | 로그아웃 | выйти |
| thinking (a model's level) | denktijd | réflexion | Nachdenken | razonamiento | ragionamento | raciocínio | 思考 | 思考 | 사고 | размышление |

## One name per thing

Decided when every text was read in all languages (2026-12-28), with the English words that set a trap. A row goes to the
translator only when a text uses the words before the brackets, so give a row one English word or phrase. A capitalized
row is a button, a page or a setting: a sentence that names it uses that label, in the language's own quotes.

| English | nl | fr | de | es | it | pt-BR | zh-CN | ja | ko | ru |
|---|---|---|---|---|---|---|---|---|---|---|
| Shop (the app Shop, capitalized; a shop or the store is the plain word) | Shop | Shop | Shop | Shop | Shop | Shop | Shop | Shop | Shop | Shop |
| store (a web shop you buy from, never "to save", an app store or only a building) | winkel | boutique | Shop | tienda | negozio | loja | 商店 | ストア | 스토어 | магазин |
| Reorders (the list of things to buy again) | Nabestellingen | Réachats | Nachbestellungen | Reposiciones | Riordini | Recompras | 复购 | 再注文 | 재주문 | Повторные покупки |
| reorder (buy again, never change the order) | nabestellen | commander à nouveau | nachbestellen | reponer | riordinare | recomprar | 复购 | 再注文 | 재주문 | заказать повторно |
| checkout (paying in a web shop, never leaving a hotel) | afrekenen | paiement | Bezahlvorgang | finalizar la compra | pagamento | finalizar a compra | 结账 | 購入手続き | 결제 | оформление заказа |
| owner (of a Machine, Fleet or project) | eigenaar | propriétaire | Inhaber | propietario | proprietario | dono | 所有者 | オーナー | 소유자 | владелец |
| phone (the device, never a call or a number) | telefoon | téléphone | Handy | móvil | telefono | celular | 手机 | スマートフォン | 휴대폰 | телефон |
| brief (what The Machine tells you, never a letter) | briefing | brief | Briefing | resumen | brief | resumo | 简报 | ブリーフ | 브리프 | сводка |
| briefing (before a meeting) | briefing | briefing | Briefing | resumen previo | briefing | briefing | 简报 | ブリーフィング | 브리핑 | сводка |
| team brief | teambriefing | brief d’équipe | Team-Briefing | resumen del equipo | brief del team | resumo da equipe | 团队简报 | チームブリーフ | 팀 브리프 | сводка команды |
| check-in (asking how it goes, never a hotel or flight) | opvolging | relance | Nachhaken | seguimiento | ricontatto | follow-up | 跟进 | 状況確認 | 상황 확인 | напоминание |
| follow-up (a message after no reply) | opvolging, 1 opvolgbericht | relance | Nachfassen, 1 Nachfassnachricht | seguimiento | ricontatto | follow-up | 跟进 | フォローアップ | 후속 연락 | повторное сообщение |
| met (had a meeting, not "got to know") | heeft ontmoet | a rencontré | hat getroffen | se reunió con | ha incontrato | se reuniu com | 见面 | 会いました | 만났어요 | встретился(лась) с |
| free (no charge, unless it is time in a calendar; "free questions" is any question) | gratis, vrij | gratuit, libre | kostenlos, frei | gratis, libre | gratis, libero | grátis, livre | 免费, 空闲 | 無料, 空き | 무료, 비어 있는 | бесплатно, свободно |
| plan (a paid ChatGPT, Claude or Machine plan; family plans are what the family does) | abonnement | forfait | Abo (yours), Tarif (a tier) | plan | piano | plano | 套餐 | プラン | 요금제 | тариф |
| may not (is not allowed to, never "might not") | mag niet | n’est pas autorisé à | darf nicht | no puede | non è autorizzato a | não pode | 无权 | 許可されていません | 허용되지 않아요 | нельзя |
| Included AI | Inbegrepen AI | IA incluse | Enthaltene KI | IA incluida | IA inclusa | IA incluída | 内置AI | 付属AI | 기본 제공 AI | Встроенный ИИ |
| hosted (a Machine we run) | gehost | hébergée | gehostet | alojada | ospitata | hospedada | 托管 | ホスティング版 | 호스팅된 | Machine в облаке |
| Talk (the button; in a sentence the voice conversation, after the comma) | Praten, spraakchat | Parler, conversation vocale | Sprechen, Sprachchat | Hablar, conversación por voz | Parla, conversazione vocale | Falar, conversa por voz | 对话, 语音对话 | 会話 | 대화 | Разговор |
| Ask (the feature where you ask The Machine) | Vragen | Demander | Fragen | Preguntar | Chiedi | Perguntar | 询问 | 質問する | 물어보기 | Спросить |
| Go through (to-dos one by one) | Doorlopen | Passer en revue | Durchgehen | Repasar | Esamina | Percorrer | 逐项处理 | 確認する | 검토하기 | Разобрать |
| Take off | Weghalen | Retirer | Entfernen | Quitar | Togli | Tirar | 移除 | 取り外す | 제거 | Снять |
| Read & edit (an access level) | Lezen en bewerken | Lecture et modification | Lesen und bearbeiten | Leer y editar | Lettura e modifica | Ler e editar | 读取和编辑 | 閲覧・編集 | 읽기 및 수정 | Чтение и изменение |
| Can do things (a connection's switch) | Kan dingen doen | Peut agir | Kann Dinge tun | Puede hacer cosas | Può eseguire azioni | Pode fazer coisas | 可以执行操作 | 操作を実行できる | 작업 수행 가능 | Может выполнять действия |
| Activity (the page) | Activiteit | Activité | Aktivität | Actividad | Movimenti | Atividade | 动态 | アクティビティ | 활동 | Активность |
| area (Work or Personal) | gebied | espace | Bereich | área | area | área | 区域 | エリア | 영역 | раздел |
| conversation | gesprek | conversation | Unterhaltung | conversación | conversazione | conversa | 对话 | 会話 | 대화 | переписка |
| thread (an email thread; Slack's own word in Slack) | gesprek, thread | fil | Unterhaltung, Thread | hilo | thread | conversa | 对话, 线程 | スレッド | 스레드 | переписка, тред |
| event (in a calendar) | afspraak | événement | Termin | evento | evento | evento | 活动 | 予定 | 일정 | событие |
| meeting | meeting | réunion | Meeting | reunión | riunione | reunião | 会议 | 会議 | 회의 | встреча |
| transcript | transcript (het) | transcription | Transkript | transcripción | trascrizione | transcrição | 转录文本 | 文字起こし | 녹취록 | расшифровка |
| teammate | teamgenoot | collègue | Teammitglied | compañero | collega | colega | 队友 | チームメンバー | 팀원 | коллега |
| connection (to a source; on LinkedIn a contact) | koppeling | connexion | Verbindung | conexión | connessione | conexão | 连接 | 接続 | 연결 | подключение |
| connector (in ChatGPT or Claude) | connector | connecteur | Connector | conector | connettore | conector | 连接器 | コネクター | 커넥터 | коннектор |
| pair (a device or this Machine) | koppelen | associer | koppeln | vincular | abbinare | parear | 配对 | ペアリング | 페어링 | сопряжение |
| sequence (on LinkedIn) | reeks | séquence | Sequenz | secuencia | sequenza | sequência | 序列 | シーケンス | 시퀀스 | последовательность |
| issue (in Linear or GitHub) | issue | ticket | Issue | incidencia | ticket | issue | 事项 | 課題 | 이슈 | задача |
| merge (code; joining people or notes is the second word) | mergen, samenvoegen | fusionner | mergen, zusammenführen | fusionar | unire | mesclar | 合并 | マージ, 統合 | 병합 | объединить |
| vault (Obsidian) | kluis | coffre | Vault | bóveda | vault | cofre | 仓库 | 保管庫 | 볼트 | хранилище |
| backup | back-up | sauvegarde | Sicherung | copia de seguridad | backup | backup | 备份 | バックアップ | 백업 | резервная копия |
| template | sjabloon (het) | modèle | Vorlage | plantilla | modello | modelo | 模板 | テンプレート | 템플릿 | шаблон |
| token | token (het) | jeton | Token (das) | token | token | token | 令牌 | トークン | 토큰 | токен |
| coding | codeer- | programmation | Programmier- | programación | programmazione | programação | 编程 | コーディング | 코딩 | программирование |
| dashboard | dashboard | tableau de bord | Dashboard | panel | dashboard (la) | painel | 控制面板 | ダッシュボード | 대시보드 | панель управления |
| newsletter | nieuwsbrief | newsletter | Newsletter | newsletter | newsletter | newsletter | 新闻邮件 | ニュースレター | 뉴스레터 | рассылка |
| spam | spam | spam | Spam | spam | spam | spam | 垃圾邮件 | 迷惑メール | 스팸 | спам |
| Help improve The Machine (the switch in Settings, Security) | Help The Machine verbeteren | Aider à améliorer The Machine | The Machine verbessern helfen | Ayudar a mejorar The Machine | Aiuta a migliorare The Machine | Ajudar a melhorar a The Machine | 帮助改进The Machine | The Machineの改善に協力 | The Machine 개선 돕기 | Помогать улучшать The Machine |
| Help topics (what questions to Help are about, counted for the team) | Help-onderwerpen | sujets de l’aide | Hilfe-Themen | temas de la ayuda | argomenti dell’aiuto | assuntos da ajuda | 帮助主题 | ヘルプのトピック | 도움말 주제 | темы вопросов в «Помощи» |
| general tips (the learnings that go to The Machine team, on the switch) | algemene tips | conseils généraux | allgemeine Tipps | consejos generales | consigli generali | dicas gerais | 通用建议 | 一般的なヒント | 일반적인 팁 | общие советы |
| votes on tips (one Machine rates a tip of another) | stemmen op tips | votes sur les conseils | Stimmen zu Tipps | votos sobre consejos | voti sui consigli | votos em dicas | 对建议的投票 | ヒントへの投票 | 팁에 대한 투표 | голоса за советы |
| as well as it can (it tries, it can miss some: never a certainty) | zo goed mogelijk | aussi bien que possible | so gut wie möglich | lo mejor posible | per quanto possibile | da melhor forma possível | 尽可能 | できる限り | 최대한 | насколько это возможно |

## Open questions for the maintainer

- German *du* and French *vous*: right register for the customers?
- *skill*: kept in Dutch and German, translated in French and Spanish.
- *Learned from a task*: a skill The Machine wrote itself from a Do it task that went well; *task* as in to-do work, not a new term.
- Italian uses informal *tu*, like Apple, Google and Spotify in Italian. Keeps "skill" in English, like Dutch and German.
- Brazilian Portuguese uses *você*. Settings reads "Configurações" (Android and web apps); iOS says "Ajustes".
- Portuguese from Portugal (and plain pt) reads Brazilian Portuguese until it has its own catalog.
- Any Chinese (zh-TW, zh-HK, zh-Hant too) reads Simplified Chinese until there is a Traditional Chinese catalog.
- Russian uses *вы*, the usual register for an app; *ты* would read too familiar.
- *to-do*: Chinese 待办, Japanese ToDo (as written in Japanese apps), Korean 할 일, Russian задача.

- **Pages** (a sidebar item) and **page**: a private page The Machine keeps up to date from messages and records, named after what it tracks. A page of notes, never a web page or a page of a book. **Pinned** means a block keeps the owner’s edits.
- *Your OpenAI key can’t use {}*, *Your API key can’t use {}*: {} is an AI model’s name, like GPT-6.1 Sol. The key itself works; the account or project it belongs to doesn’t allow that model. *Your OpenAI project* is a project in the owner’s account at OpenAI, not one in The Machine.
