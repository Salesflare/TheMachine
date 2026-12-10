// What of a visited address may leave the browser (extension/sanitize.js). The same cases run against the Machine's
// own check in tests/test_browser_history.py. Run: node --test extension/tests/ (tests/test_browser_extension.py runs it too).
'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const Sanitize = require('../sanitize.js');

const fixture = JSON.parse(fs.readFileSync(path.join(__dirname, 'sanitize-cases.json'), 'utf8'));

test('every shared case: kept as the Machine keeps it, or left out for the same reason', () => {
  for (const c of fixture.cases) {
    const got = Sanitize.clean(c.url, fixture.options);
    if (c.drop) {
      assert.deepEqual(got, {drop: c.drop}, c.url);
    } else {
      assert.equal(got.url, c.clean, c.url);
      assert.deepEqual(got.search, c.search, c.url);
    }
  }
});

test('a visit’s deletion key is its address as key rules 1 cleaned it, the same on the Machine', () => {
  for (const c of fixture.deletion_keys) assert.equal(Sanitize.clean(c.url, {rules: 1}).url, c.rules_1, c.url);
  const crypto = require('node:crypto');
  for (const c of fixture.deletion_keys) {
    assert.equal(crypto.createHash('sha256').update('browser\n' + c.rules_1).digest('hex').slice(0, 32), c.sha256, c.url);
  }
});

test('cleaning is idempotent: a kept address cleaned again gives itself, so a removal’s key is the visit’s', () => {
  for (const c of fixture.cases.filter(x => !x.drop)) {
    const once = Sanitize.clean(c.url, fixture.options);
    const twice = Sanitize.clean(once.url, fixture.options);
    assert.equal(twice.url, once.url, c.url);
    assert.deepEqual(twice.search, once.search, c.url);
  }
});

test('a kept address never carries a fragment, a password or a query string it was not allowed', () => {
  for (const c of fixture.cases.filter(x => !x.drop)) {
    const url = new URL(Sanitize.clean(c.url, fixture.options).url);
    assert.equal(url.hash, '');
    assert.equal(url.username + url.password, '');
    for (const key of url.searchParams.keys()) assert.ok(['q', 'tbm', 'udm', 'v', 'id'].includes(key), c.url + ' kept ' + key);
  }
});

test('an excluded domain covers its subdomains but not a look-alike', () => {
  const opts = {exclusions: ['example.org']};
  assert.equal(Sanitize.clean('https://news.example.org/x', opts).drop, 'excluded');
  assert.equal(Sanitize.clean('https://notexample.org/x', opts).drop, undefined);
});

test('what a person types to exclude becomes a domain', () => {
  assert.equal(Sanitize.domainOf(' https://www.Example.com/path '), 'example.com');
  assert.equal(Sanitize.domainOf('news.example.co.uk'), 'news.example.co.uk');
  for (const bad of ['', 'localhost', 'not a domain', '..com']) assert.equal(Sanitize.domainOf(bad), null, bad);
});

test('every shared title: kept as the Machine keeps it, or left out', () => {
  for (const t of fixture.titles) {
    const kept = Sanitize.title(t.title, Sanitize.clean(t.url, fixture.options));
    assert.equal(kept, t.out, t.title);
    assert.doesNotThrow(() => encodeURIComponent(kept));
  }
});

test('a cut never splits a character, so a long search with emoji still encodes', () => {
  const q = 'a' + ' x\u{1F600}'.repeat(400);
  const got = Sanitize.clean('https://www.google.com/search?q=' + encodeURIComponent(q));
  assert.equal(Array.from(got.search.q).length, 300);
  assert.doesNotThrow(() => encodeURIComponent(got.search.q));
  assert.equal(Sanitize.cut('a\u{1F600}b', 2), 'a\u{1F600}');
});
