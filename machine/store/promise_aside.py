"""What a promise a second look set aside is called (machine/app/promise_look.py): its log line, and the SQL that leaves it
out. A set-aside promise was never called off by anyone, only found to be no promise: status dropped, and SET_ASIDE is
the last line of its log. Its own file, since what tells of promises (earlier_notes.py, records.py) loads before promises.py."""

SET_ASIDE = 'set_aside'
NOT_ASIDE = "coalesce((SELECT l.kind FROM promise_log l WHERE l.promise_id=p.id ORDER BY l.id DESC LIMIT 1),'')!='set_aside'"  # on promises p
