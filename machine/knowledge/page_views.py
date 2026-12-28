"""The tables a page's queries read (page_query.py), and how a row goes in. They are made in a database in memory for one page and are gone with it: nothing here is
in the Machine's own database, and no text of it is ever on disk. The comments are what the model reads about each one."""

VIEWS = {
    'now': '''CREATE TABLE now( -- one row
 today TEXT, weekday TEXT, time TEXT, week TEXT, -- week: the Monday of this week
 month TEXT, year TEXT, -- '2026-12', '2026'
 month_start TEXT, year_start TEXT -- '2026-12-01', '2026-01-01': for date(), like date(month_start,'-1 month')
)''',
    'period': '''CREATE TABLE period( -- spans of time by name, both days in it: day BETWEEN first AND last. The page says the days by itself
 name TEXT, first TEXT, last TEXT) -- this week, last week, next week, this weekend, this month, last month, next month, last 7 days, next 7 days, last 30 days, next 30 days, this quarter, last quarter, this year, last year; this spring, this summer, this autumn, this winter (the one that is on or was last), next spring and so on''',
    'person': '''CREATE TABLE person( -- everyone they are in touch with
 name TEXT, headline TEXT, -- headline: their own line on LinkedIn, or their title
 position TEXT, position_group TEXT, -- position_group: founder (CEOs and managing directors are in it too: for founders only, also has(headline,'founder,oprichter,gründer,fondat,fundador'); show the position next to each name), sales, marketing, technology, product, design, operations, finance, people (HR, recruiting), consulting, support, legal, health, education, media, other; none: a slogan, no job. Read by meaning, so right in every language
 organization TEXT, organization_src TEXT, -- where they work. organization_src is in organization.src when it is known by their mail address; NULL when only their own headline names it
 city TEXT, country TEXT, industry TEXT, -- of their organization; NULL: not known
 tags TEXT, -- 'Investor, Reseller'; use has(tags,'investor')
 birthday TEXT, next_birthday TEXT, birth_year INTEGER, -- '12-16', '2026-12-16'; NULL: not known
 last_contact TEXT, -- day of the last message or meeting with this person, in any app and at any of their addresses
 email TEXT, phone TEXT, known_by TEXT, -- known_by: their mail address and number, or the app
 colleague INTEGER, -- 1: writes from the owner's own company
 namesakes INTEGER, -- how many other rows have exactly the same name: nobody knows whether they are one person
 side TEXT, src TEXT)''',
    'person_app': '''CREATE TABLE person_app( -- per person and app: how often and when they last wrote or were written to there
 person TEXT, person_src TEXT, app TEXT, messages INTEGER, last_day TEXT, side TEXT, src TEXT)''',
    'organization': '''CREATE TABLE organization( -- everyone with a mail address of their own domain. A company named only in somebody's headline is not here
 name TEXT, known INTEGER, -- known: 1 when it was looked up, tagged or is on a card: “my companies” are known=1. 0 says nothing about who they are: a small customer who writes, a shop, an airline. Nothing marks who is a customer
 industry TEXT, city TEXT, country TEXT, people INTEGER, -- people: how many they know there
 tags TEXT, last_contact TEXT, -- last_contact: with anybody there, so not that of one person
 side TEXT, src TEXT)''',
    'board': '''CREATE TABLE board( -- the stages of each board, in order
 board TEXT, about TEXT, no INTEGER, stage TEXT, ended TEXT, -- ended: 'won' or 'lost' for a stage in which it is over, NULL for one in which it still goes on
 side TEXT, src TEXT)''',
    'project': '''CREATE TABLE project( -- the cards on the boards: deals, jobs
 name TEXT, board TEXT, stage TEXT, stage_no INTEGER, open INTEGER, ended TEXT, -- open: 1 while it goes on, 0 when it is closed or in a stage that means it is over; ended: 'won' (or done), 'lost', NULL while it goes on or when nobody said how
 since TEXT, days_there INTEGER, -- since: the day it came in this stage
 added TEXT, closed TEXT, value REAL, -- value: in the owner's own currency, {value:money}
 organization TEXT, next_step TEXT,
 newer TEXT, -- the last message with anybody there since it came in this stage: 'message id · day · app · who: words'. NULL: none
 side TEXT, src TEXT)''',
    'project_move': '''CREATE TABLE project_move( -- every time a card came in a stage; from_stage NULL: new on the board
 project TEXT, project_src TEXT, board TEXT, from_stage TEXT, to_stage TEXT, day TEXT, days_before INTEGER, -- days_before: days it was in from_stage
 stage_now TEXT, moved_again TEXT, -- where the card is now, and the day of its next move after this one (NULL: it is still there): a card that went back or stopped may have returned since
 side TEXT, src TEXT)''',
    'todo': '''CREATE TABLE todo( -- their to-dos
 title TEXT, state TEXT, -- open, later, done, not needed
 made TEXT, finished TEXT, due TEXT, days_late INTEGER, -- days_late: how many days an open one is past its due day, NULL when it isn't
 side TEXT, src TEXT)''',
    'promise': '''CREATE TABLE promise( -- what was promised
 by_owner INTEGER, -- 1: the owner promised it to who; 0: who promised it to the owner
 who TEXT, what TEXT, due TEXT, state TEXT, -- open, kept, or over
 made TEXT, days_late INTEGER, -- as in todo
 newer TEXT, -- the last message with who since it was made, in any app, as in project: it may have been kept, moved or asked for again
 side TEXT, src TEXT)''',
    'calendar': '''CREATE TABLE calendar( -- everything in their calendar, 400 days back and ahead: what was planned, not that it was done. A meeting has alone=0; alone=1 is what they do by themselves
 title TEXT, day TEXT, weekday TEXT, week TEXT, start TEXT, end TEXT, -- week: its Monday; start '10:00', '' for a whole day
 hours REAL, alone INTEGER, people INTEGER, others TEXT, -- others: their names when there are two, else one and how many more; everyone, a row each, is in calendar_person
 past INTEGER, side TEXT, src TEXT)''',
    'calendar_person': '''CREATE TABLE calendar_person( -- who else is in it, a row each
 calendar_src TEXT, title TEXT, day TEXT, start TEXT, person TEXT, person_src TEXT, side TEXT, src TEXT)''',
    'document': '''CREATE TABLE document( -- shared with them
 title TEXT, shared_by TEXT, day TEXT, side TEXT, src TEXT)''',
    'goal': '''CREATE TABLE goal(text TEXT, state TEXT, since TEXT, reached TEXT, side TEXT, src TEXT)''',
    'routine': '''CREATE TABLE routine( -- what The Machine does by itself for them, again and again. last_run NULL: no run is known
 name TEXT, state TEXT, last_run TEXT, next_run TEXT, next_time TEXT, side TEXT, src TEXT)''',
    'metric': '''CREATE TABLE metric( -- numbers a connected service measures, per day
 service TEXT, name TEXT, brand TEXT, own INTEGER, ai_model TEXT, day TEXT, value REAL, unit TEXT, -- own: 1 for their own brand; ai_model NULL: all together
 measured INTEGER, -- 0: the service only repeats the last measured day: never the latest number, never drawn
 side TEXT, src TEXT)''',
    'message': '''CREATE TABLE message( -- only the messages your find calls brought; a row once
 id INTEGER, day TEXT, time TEXT, app TEXT, mine INTEGER, -- mine: 1 when the owner wrote it
 person TEXT, person_src TEXT, chat TEXT, subject TEXT, text TEXT, -- person: who wrote it, or who the owner wrote to
 answered INTEGER, -- 1: the owner wrote back after it in the same conversation
 wrote_after TEXT, -- where else the owner wrote to this person after it, as in project.newer: read whether that answers it. NULL: nowhere
 newer TEXT, -- the last message from this person after it, in any app: read whether it still stands. NULL: none
 organization TEXT, -- where that person works, when it is known: a customer is called by this
 side TEXT, src TEXT)''',
    'found': '''CREATE TABLE found(search TEXT, message INTEGER, place INTEGER) -- which find ('s1') brought which message.id''',
    'note': '''CREATE TABLE note( -- what you wrote down from messages (write_down)
 list TEXT, what TEXT, who TEXT, code TEXT, amount REAL, currency TEXT, per TEXT, -- per: once, month, year, night
 day TEXT, time TEXT, until_day TEXT, until_time TEXT, said TEXT, message INTEGER, -- message: message.id
 side TEXT, src TEXT)''',
}
INSERTS = {
    'now': 'INSERT INTO now VALUES(?,?,?,?,?,?,?,?)',
    'period': 'INSERT INTO period VALUES(?,?,?)',
    'person': 'INSERT INTO person VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
    'person_app': 'INSERT INTO person_app VALUES(?,?,?,?,?,?,?)',
    'organization': 'INSERT INTO organization VALUES(?,?,?,?,?,?,?,?,?,?)',
    'board': 'INSERT INTO board VALUES(?,?,?,?,?,?,?)',
    'project': 'INSERT INTO project VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
    'project_move': 'INSERT INTO project_move VALUES(?,?,?,?,?,?,?,?,?,?,?)',
    'todo': 'INSERT INTO todo VALUES(?,?,?,?,?,?,?,?)',
    'promise': 'INSERT INTO promise VALUES(?,?,?,?,?,?,?,?,?,?)',
    'calendar': 'INSERT INTO calendar VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)',
    'calendar_person': 'INSERT INTO calendar_person VALUES(?,?,?,?,?,?,?,?)',
    'document': 'INSERT INTO document VALUES(?,?,?,?,?)',
    'goal': 'INSERT INTO goal VALUES(?,?,?,?,?,?)',
    'routine': 'INSERT INTO routine VALUES(?,?,?,?,?,?,?)',
    'metric': 'INSERT INTO metric VALUES(?,?,?,?,?,?,?,?,?,?,?)',
    'message': 'INSERT INTO message VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
    'found': 'INSERT INTO found VALUES(?,?,?)',
    'note': 'INSERT INTO note VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
}
