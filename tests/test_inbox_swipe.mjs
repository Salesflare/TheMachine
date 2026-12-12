import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
// An Inbox row's swipe (dashboard/inbox-swipe.js): when a move turns sideways, when letting go commits, and the screen
// edges left to the phone. The browser side is in test_inbox_actions_dashboard.mjs. Reads only its own part, not the
// whole page, so other dashboard changes don't run it.
const html=readFileSync(new URL('../dashboard/inbox-swipe.js',import.meta.url),'utf8'),from=html.indexOf('// @swipe-rules'),to=html.indexOf('// @end-swipe-rules');
assert.ok(from>0&&to>from,'the swipe rules are marked in inbox-swipe.js');
const {IB_SWIPE,ibSwipeLock,ibSwipeArmed,ibSwipeEnd,ibSwipeEdge}=new Function(html.slice(from,to)+
 '\n;return {IB_SWIPE,ibSwipeLock,ibSwipeArmed,ibSwipeEnd,ibSwipeEdge}')();

// Direction lock: sideways only past 10 px and more than 1.5 times the vertical move; anything else past 10 px scrolls
assert.equal(ibSwipeLock(0,0),null);
assert.equal(ibSwipeLock(8,2),null,'still too small to tell');
assert.equal(ibSwipeLock(10,0),null,'10 px is not yet more than 10');
assert.equal(ibSwipeLock(11,0),'x');
assert.equal(ibSwipeLock(-11,3),'x','either way');
assert.equal(ibSwipeLock(15,10),'y','1.5 times is not more than 1.5 times: a diagonal scrolls');
assert.equal(ibSwipeLock(16,10),'x');
assert.equal(ibSwipeLock(12,-30),'y');
assert.equal(ibSwipeLock(3,11),'y','a scroll');
assert.equal(ibSwipeLock(0,-40),'y');

// Commit point: 38% of the row, within the 35-40% Gmail and Apple Mail use
assert.ok(IB_SWIPE.commit>=.35&&IB_SWIPE.commit<=.4);
assert.equal(ibSwipeArmed(147,390),false);
assert.equal(ibSwipeArmed(148.2,390),true);
assert.equal(ibSwipeArmed(-148.2,390),true);

// Letting go: past the point commits that way; short of it springs back unless it was a fling the same way
assert.equal(ibSwipeEnd(0,390),null);
assert.equal(ibSwipeEnd(200,390),'right');
assert.equal(ibSwipeEnd(-200,390),'left');
assert.equal(ibSwipeEnd(100,390,.2),null,'a slow short swipe springs back');
assert.equal(ibSwipeEnd(-100,390,-.1),null);
assert.equal(ibSwipeEnd(60,390,1.2),'right','a fling commits');
assert.equal(ibSwipeEnd(-60,390,-.6),'left');
assert.equal(ibSwipeEnd(60,390,-1.2),null,'a fling back the other way does not');
assert.equal(ibSwipeEnd(20,390,2),null,'a twitch is no fling');
assert.equal(ibSwipeEnd(200,390,-2),'right','past the point it commits whatever the last move');

// The edges: the phone's Back and the side menu's own swipe start there
assert.equal(ibSwipeEdge(10,390),true);
assert.equal(ibSwipeEdge(23,390),true);
assert.equal(ibSwipeEdge(24,390),false);
assert.equal(ibSwipeEdge(200,390),false);
assert.equal(ibSwipeEdge(380,390),true);
console.log('inbox swipe ok');
