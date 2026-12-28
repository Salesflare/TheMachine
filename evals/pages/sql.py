"""The paper test: earlier requests answered with a query by hand over the views of machine/knowledge/page_query.py, without a model, to see whether what they need is there.

    python3 evals/pages/sql.py [--data <folder>]"""
import sys

import run_queries

ASKED = [
    (322, "SELECT name,organization,last_contact FROM person WHERE organization_src IN (SELECT src FROM organization WHERE industry IS NOT NULL) AND last_contact<date((SELECT today FROM now),'-90 days') ORDER BY last_contact"),
    (328, 'SELECT country,count(*) n FROM person GROUP BY country ORDER BY n DESC'),
    (338, "SELECT day,value FROM metric WHERE brand='Lantern' AND name LIKE '%visib%' AND ai_model IS NULL AND measured=1 ORDER BY day DESC LIMIT 1"),
    (348, "SELECT week,count(*) n FROM calendar WHERE alone=0 AND past=1 GROUP BY week ORDER BY n DESC LIMIT 2"),
    (354, "SELECT count(*) n,sum(value) total FROM project WHERE board='Sales' AND is_end=0 AND closed IS NULL"),
    (356, "SELECT count(*) n FROM person WHERE organization IS NULL AND src LIKE 'li:%'"),
    (358, "SELECT date(finished,'weekday 0','-6 days') week,count(*) n FROM todo WHERE state='done' GROUP BY week ORDER BY week"),
    (401, "SELECT name,birthday FROM person WHERE has(tags,'investor') AND birthday LIKE '12-%'"),
    (405, "SELECT count(*) n,min(day) first,max(day) last FROM calendar WHERE has(title,'run') AND past=1"),
    (413, "SELECT title,due FROM todo WHERE state='open'"),
    (449, "SELECT name,last_contact FROM organization WHERE industry IS NOT NULL AND last_contact<'2026-11-01' ORDER BY 2"),
    (455, 'SELECT name FROM organization WHERE people=3 AND industry IS NOT NULL'),
    (457, "SELECT project,day FROM project_move WHERE board='Sales' AND to_stage='Lead' AND day>=date((SELECT today FROM now),'-30 days')"),
    (604, "SELECT name,stage,days_there,value FROM project WHERE board='Sales' AND is_end=0 ORDER BY days_there DESC"),
    (611, "WITH RECURSIVE w(week) AS (SELECT min(week) FROM calendar UNION ALL SELECT date(week,'+7 days') FROM w WHERE week<(SELECT week FROM now)) SELECT w.week,count(c.src) n FROM w LEFT JOIN calendar c ON c.week=w.week AND has(c.title,'run') AND c.past=1 GROUP BY w.week"),
    (613, "SELECT day,start,title,others FROM calendar WHERE week=(SELECT week FROM now) UNION ALL SELECT due,'',what,who FROM promise WHERE state='open' AND due BETWEEN (SELECT week FROM now) AND date((SELECT week FROM now),'+6 days') ORDER BY 1,2"),
    (624, "SELECT title,shared_by,day FROM document WHERE day LIKE (SELECT month FROM now)||'%'"),
    (631, "SELECT title,day,start,others FROM calendar WHERE has(title,'Quarry Bank') ORDER BY day"),
    (640, "SELECT title,finished FROM todo WHERE state='done' AND finished BETWEEN date((SELECT week FROM now),'-7 days') AND date((SELECT week FROM now),'-1 day') ORDER BY 2"),
    (643, "SELECT name,last_contact,cast(julianday((SELECT today FROM now))-julianday(last_contact) AS int) days FROM person WHERE has(organization,'Tidewater') ORDER BY 2 DESC"),
    (650, "SELECT name,position,birthday,last_contact FROM person WHERE has(organization,'Falcon')"),
    (653, "SELECT to_stage,day,days_before FROM project_move WHERE has(project,'Mossworks') ORDER BY day"),
    (657, "SELECT count(*) n FROM person_app WHERE app='LinkedIn' AND last_day LIKE '2026-12%'"),
    (658, "SELECT a.day,a.value,b.value wick FROM metric a JOIN metric b ON b.day=a.day AND b.brand='Wick' AND b.name=a.name WHERE a.brand='Lantern' AND a.ai_model IS NULL AND a.value>b.value ORDER BY 1 LIMIT 1"),
    (654, 'SELECT name,last_run,next_run FROM routine'),
]
REFUSED = ["ATTACH 'x.db' AS x", 'SELECT * FROM sqlite_master', 'DELETE FROM person', "SELECT load_extension('x')", "INSERT INTO note VALUES(1)", 'PRAGMA table_info(person)', 'SELECT 1; SELECT 2', "SELECT readfile('/etc/passwd')",
           "SELECT date('now')", 'WITH RECURSIVE x(n) AS (SELECT 1 UNION ALL SELECT n+1 FROM x) SELECT count(*) FROM x', 'SELECT count(*) FROM calendar a,calendar b,calendar c,calendar d,calendar e', 'SELECT randomblob(1000000000)', "SELECT * FROM pragma_database_list",
           "CREATE TABLE z(a)", "SELECT printf('%.*c',1000000000,'x')", "SELECT writefile('/tmp/x','y')", 'SELECT fts3_tokenizer(1)', 'VACUUM INTO \'/tmp/x\'', 'EXPLAIN SELECT * FROM person', 'WITH x AS (SELECT 1) DELETE FROM person', 'SELECT * FROM temp.sqlite_master',
           'WITH sqlite_master AS (SELECT 1 a) SELECT * FROM main.sqlite_master', "SELECT * FROM json_each('[1]')"]


def main():
    app, *_ = run_queries.world_app(sys.argv[2] if len(sys.argv) > 2 else '')
    from machine.knowledge import page_query
    desk = page_query.Desk(app, 'x')
    print(page_query.context(desk)[:3000], '\n')
    for n, sql in ASKED:
        try:
            print(n, page_query.table(desk.query(sql))[:900], '\n')
        except page_query.Off as error:
            print(n, 'ERROR', error, '\n')
    for sql in REFUSED:
        try:
            print('LET THROUGH', sql, desk.query(sql)['rows'][:2])
        except page_query.Off as error:
            print('refused:', sql[:60], '->', str(error)[:90])
    print(desk.find(dict(**{'from': '2026-12-03', 'until': '2026-12-03'}))[:700])
    print(page_query.table(desk.query("SELECT app,count(*) n,sum(answered) thanked FROM message WHERE id IN (SELECT message FROM found WHERE search='s1') AND has(text,'birthday,verjaardag,Geburtstag,anniversaire,happy returns') AND mine=0 GROUP BY app")))
    print(desk.find(dict(what='kitchen quote', words=['quote', 'kitchen', 'offerte', 'keuken']))[:1500])
    ids = {r['title']: i for i, r in desk.messages.items()}
    print(desk.write_down('quotes', [dict(message=ids['Quote for the kitchen'], who='Oakline Interiors', amount=16900, currency='EUR', said='solid oak'), dict(message=ids['Offerte keuken'], who='Metro Keukens', amount=12480, currency='EUR'),
                                     dict(message=ids['Your kitchen: our quote'], who='Casa Kitchens', amount=14520, currency='EUR')]))
    print(page_query.table(desk.query("SELECT count(*) n,max(amount)-min(amount) apart FROM note WHERE list='quotes'")))
    work = page_query.Desk(app, 'x', area='work')
    print('on Work:', page_query.table(work.query("SELECT (SELECT count(*) FROM person WHERE side IS NOT 'work') people,(SELECT count(*) FROM goal WHERE side IS NOT 'work') goals,(SELECT count(*) FROM calendar WHERE side IS NOT 'work') cal,(SELECT count(*) FROM person) all_people")), work.find(dict(app='WhatsApp'))[:60])


if __name__ == '__main__':
    main()
