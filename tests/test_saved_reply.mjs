// A to-do's run ends at its save (openclaw-plugin/saved-reply.ts): only a save that landed, or a blocker, ends it; anything
// that leaves the run something to do goes back to the model.
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {savedReply} from '../openclaw-plugin/saved-reply.ts';

const ends = (action, answer) => !!savedReply(action, answer).details?.sourceReply?.text;
for (const status of ['prepared', 'completed', 'snoozed', 'held']) assert.ok(ends('prepare', {status}), status);
assert.ok(ends('prepare', {status: 'prepared', procedure: 'kept: after a check it becomes a skill'}));
assert.ok(ends('preparation_blocked', {status: 'blocked'}));
assert.ok(!ends('prepare', {status: 'prepared', procedure: 'not kept: it names a person'}), 'it may give the how-to again');
for (const answer of [undefined, null, {}, {status: 'waiting_for_slack'}]) assert.ok(!ends('prepare', answer));
assert.ok(!ends('preparation_blocked', {}));
for (const action of ['status', 'related', 'remember_fact', 'begin_analysis', 'finish_analysis', 'slack_read']) assert.ok(!ends(action, {status: 'prepared'}), action);

// Only a to-do's own run: a review, a routine and the owner's own chat go on after a prepare
const source = await readFile(new URL('../openclaw-plugin/index.ts', import.meta.url), 'utf8');
assert.match(source, /const toDoRun = \/\^agent:main:assistant-review-preparation-\/\.test\(key\);/);
assert.match(source, /\.\.\.\(toDoRun \? \{canDeliverSourceReply: true\} : \{\}\)/);
assert.match(source, /\.\.\.\(toDoRun \? savedReply\(params\.action, answer\) : \{\}\)/);
console.log('Runs end at their save.');
