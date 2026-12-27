import importlib.util
from pathlib import Path
import contextlib,io,json,unittest
from unittest.mock import patch
spec=importlib.util.spec_from_file_location('assistant_cli',Path(__file__).parent.parent.joinpath('cli.py'));cli=importlib.util.module_from_spec(spec);spec.loader.exec_module(cli)
config={'port':0,'accounts':[{'id':'work'},{'id':'home'}]}
def task(id,status,**extra):return {'id':id,'status':status,'title':'Task '+id,'body':'Body','created_at':'2026-10-10T10:00:00+00:00','account_ids':'["work"]','event_ids':'[1]',**extra}
STATUS={'suggestions':[task('aaa111','pending'),task('aab222','prepared'),task('bbb333','snoozed',snoozed_until='2026-10-12T07:00:00+00:00'),task('ccc444','completed')],
        'decisions':[{'suggestion_id':'aaa111','choice':'other','source':'telegram','feedback':'shorter please','created_at':'2026-10-10T11:00:00+00:00'}],
        'connectors':[],'analyses':[],'review_health':{}}

class CliTests(unittest.TestCase):
 def run_cli(self,*argv,responses=None):
  calls=[]
  def fake(cfg,action,args=None):
   calls.append((action,args))
   if action in cli.assistant.OWNER_ACTIONS:raise cli.CliError('refused')
   return (responses or {}).get(action,STATUS)
  out=io.StringIO()
  with patch.object(cli,'call',side_effect=fake),patch.object(cli,'load_config',return_value=config),contextlib.redirect_stdout(out):
   cli.main(list(argv))
  return out.getvalue(),calls

 def test_tasks_default_matches_dashboard_outstanding(self):
  out,_=self.run_cli('tasks','--json');self.assertEqual([t['id'] for t in json.loads(out)],['aaa111','aab222'])
  out,_=self.run_cli('tasks','--later','--json');self.assertEqual([t['id'] for t in json.loads(out)],['bbb333'])
  out,_=self.run_cli('tasks','--all','--json');self.assertEqual(len(json.loads(out)),4)

 def test_show_accepts_unique_prefix_and_reads_task_evidence_only(self):
  out,calls=self.run_cli('show','bbb','--json',responses={'status':STATUS,'events':[{'id':1}]})
  self.assertEqual(json.loads(out)['task']['id'],'bbb333')
  self.assertIn(('events',{'account_ids':['work'],'event_ids':[1],'limit':1,'full':True}),calls)
  with self.assertRaises(SystemExit):self.run_cli('show','aa')  # ambiguous
  with self.assertRaises(SystemExit):self.run_cli('show','zzz')

 def test_show_lists_written_feedback(self):
  out,_=self.run_cli('show','aaa','--no-evidence');self.assertIn('shorter please',out)

 def test_search_defaults_to_all_configured_accounts(self):
  _,calls=self.run_cli('search','pricing',responses={'events':[]})
  self.assertEqual(calls[0],('events',{'account_ids':['work','home'],'query':'pricing','limit':20,'full':True}))

 def test_owner_decisions_are_refused_before_reaching_the_service(self):
  with patch.object(cli.urllib.request,'urlopen') as urlopen,self.assertRaises(cli.CliError):
   cli.call(config,'decide',{'suggestion_id':'aaa111','choice':'complete'})
  urlopen.assert_not_called()

 def test_prepare_sends_full_task_id(self):
  _,calls=self.run_cli('prepare','aab','--body','  Short brief.  ',responses={'status':STATUS,'prepare':{'status':'prepared'}})
  self.assertEqual(calls[-1],('prepare',{'suggestion_id':'aab222','body':'Short brief.'}))

 def test_reviews_exposes_saved_outcome_and_run_history(self):
  status={**STATUS,'review_runs':[{'run_id':'abc','status':'error','started_at':'2026-10-13T08:00:00+00:00',
      'review_saved':True,'checked_count':40,'pending_count':0,'duration_seconds':90,
      'error':'model_idle_timeout','error_phase':'model'}]}
  out,_=self.run_cli('reviews','--json',responses={'status':status})
  self.assertEqual(json.loads(out)['runs'][0]['checked_count'],40)
  out,_=self.run_cli('reviews',responses={'status':status})
  self.assertIn('40 signal versions saved',out);self.assertIn('model_idle_timeout (model)',out)

 def test_fleet_pair_keeps_its_token_private_and_points_the_config_at_it(self):
  import os,tempfile
  with tempfile.TemporaryDirectory() as d:
   path=Path(d)/'config.json';path.write_text(json.dumps({'database':str(Path(d)/'events.sqlite'),'accounts':[{'id':'work','email':'me@acme.example','boundary':'work:Acme'}],'credentials':{},'fleet_relay_url':'https://old.example'}))
   with patch.object(cli.assistant.fleet,'pair',return_value={'token':'fd_secret','label':'Laptop'}) as pair,contextlib.redirect_stdout(io.StringIO()) as out:
    cli.main(['--config',str(path),'fleet-pair','ABCD-EFGH','--label','Laptop','--relay','https://ignored.example'])
   pair.assert_called_once_with('ABCD-EFGH','Laptop',['me@acme.example'])
   saved=json.loads(path.read_text());token=Path(saved['credentials']['fleet'])
   self.assertEqual(('fleet_relay_url' in saved,token.read_text().strip(),oct(token.stat().st_mode&0o777)),(False,'fd_secret','0o600'))
   self.assertNotIn('fd_secret',out.getvalue())
   with patch.object(cli.assistant.fleet,'pair',return_value={'token':'fd_secret','label':'Laptop'}),contextlib.redirect_stdout(io.StringIO()):
    cli.main(['--config',str(path),'fleet-pair','ABCD-EFGH','--network','https://ignored.example'])  # the new name of --relay
   with self.assertRaises(SystemExit):cli.main(['--config',str(Path(d)/'none.json'),'fleet-pair','X'])

class ActivityCounts(unittest.TestCase):
 def test_numbers_per_day_only_from_a_sealed_database_it_never_writes_to(self):
  import os,tempfile
  from machine.runs import activity
  with tempfile.TemporaryDirectory() as d:
   path=Path(d)/'events.sqlite';store=cli.assistant.Store(path,protect=True);at=cli.assistant.now()
   with store.connect() as db:
    db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES('aaa111','k','Reply to Sam','Private','[]','[]','completed',?)",(at,))
    db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES('d1','aaa111','complete','secret words','dashboard',?)",(at,))
   def run(*argv):
    out=io.StringIO()
    with patch.object(cli,'load_config',return_value={**config,'database':str(path)}),patch.object(cli,'call',side_effect=AssertionError('asks the service nothing')),contextlib.redirect_stdout(out):cli.main(['activity',*argv])
    return out.getvalue()
   real,opened=cli.sqlite3.connect,[]
   with patch.object(cli.sqlite3,'connect',side_effect=lambda *a,**k:(opened.append(a[0]),real(*a,**k))[1]):said=json.loads(run('--json'))
   self.assertTrue(opened and all(str(o).endswith('?mode=ro') for o in opened),opened)
   self.assertEqual((set(said),len(said['days']),said['days'][-1]['done']),({'days','worth','fell'},7,1))
   self.assertTrue(all(set(day)=={'day',*activity.KINDS} and all(type(v) is int for k,v in day.items() if k!='day') for day in said['days']))
   text=run();self.assertIn('done after writing',text);self.assertEqual(len(text.split('\nWorth it')[0].strip('\n').splitlines()),1+len(activity.KINDS))
   for secret in ('Sam','Private','secret','aaa111'):self.assertNotIn(secret,text+json.dumps(said))
   with self.assertRaises(SystemExit),contextlib.redirect_stderr(io.StringIO()),patch.object(cli,'load_config',return_value={**config,'database':str(Path(d)/'none.sqlite')}):cli.main(['activity'])
   self.assertFalse(os.path.exists(Path(d)/'none.sqlite'))

class MeetingNotes(unittest.TestCase):
 def test_a_days_meetings_show_their_start_as_every_other_time(self):
  found={'day':'2026-12-10','meetings':[{'event_id':7,'title':'Budget round','start':'Thu 2026-12-10 14:00 +01:00','has_notes':True},
                                        {'event_id':8,'title':'Fair','start':'Wed 2026-12-09','all_day':True,'has_notes':False}]}
  asked=type('A',(),{'event':None,'file':None,'remove':False,'day':'2026-12-10','query':None,'json':False})
  with patch.object(cli,'call',return_value=found),contextlib.redirect_stdout(io.StringIO()) as out:cli.cmd_meeting_notes({},asked)
  lines=out.getvalue().splitlines()
  self.assertIn(cli.local('2026-12-10T13:00:00+00:00')+'  Budget round  (has notes)',lines[0])
  self.assertRegex(lines[1],r'(Dec 9|9 Dec), all day  Fair')


if __name__=='__main__':unittest.main()
