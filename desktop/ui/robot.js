// The robot: a click opens or closes the box, a drag moves it, a right click or Menu key opens the box on its menu. A dot while
// something is new since the person last looked. Hidden, a click brings it back. It blinks now and then, never with reduced motion.
(function () {
  'use strict';
  const {core: {invoke}, event: {listen}} = window.__TAURI__;
  const robot = document.getElementById('robot'), face = document.getElementById('face'), dot = document.getElementById('dot');
  const t = window.MachineText;
  const FAR = 6; // pixels before a press is a drag
  // asked: a Control-click (macOS) asks for the menu, and its click comes after that
  let press = null, dragged = false, asked = false, frame = 0, hidden = false, fresh = false;

  function show(news, away) {
    fresh = news;
    dot.hidden = !fresh;
    hidden = away;
    robot.setAttribute('aria-label', away ? t.robotHidden : fresh ? t.robotDot : t.robot);
    robot.title = away ? t.robotHidden : '';
  }
  show(false, false);
  listen('dot', e => show(e.payload === true, hidden));
  // As in the dashboard (robot-eyes.js is its file): his hand is up while he has something to tell (src/speak.rs), and he thinks
  // while a to-do is being prepared
  const him = robotEyes(face, 'img/');
  let hand = false, busy = false, asking = 0;
  function pose(tries = 20) {
    clearTimeout(asking);
    if (!him.pose(hand ? 'hand' : busy ? 'think' : 'calm') && tries) asking = setTimeout(() => pose(tries - 1), 300); // its pictures still come
  }
  function raise(on) {
    if (on && !hand) him.tap();
    hand = on;
    robot.classList.toggle('hand', on);
    pose();
  }
  him.ready.then(() => pose());
  listen('hand', e => raise(e.payload === true));
  listen('hidden', e => show(fresh, e.payload === true));
  listen('box', e => robot.setAttribute('aria-expanded', String(e.payload === true)));
  invoke('robot_state').then(s => { show(s.dot, s.hidden); raise(s.hand); });

  // The dashboard's list (list.js), from what the Machine answered
  let list = new window.ForYou(), of = null;
  async function news() {
    const {news, added} = await invoke('robot_take');
    for (const n of news) {
      if (n.machine !== of) { of = n.machine; list = new window.ForYou(); }
      const fits = list.take(n), all = fits ? list.list() : [];
      busy = all.some(t => t.working);
      pose();
      await invoke('robot_list', {machine: of, todos: fits ? all.slice(0, 3) : null, marks: all.map(x => x.mark), name: fits ? list.name() : '', hour12: fits && list.hour12(), added: fits ? list.added(added, all) : []});
    }
  }
  let turn = Promise.resolve();
  const take = () => { turn = turn.then(news).catch(() => {}); };
  listen('news', take).then(take);
  // Without a robot the system says what it would
  listen('notify', e => { const [title, line] = window.Parts.said(e.payload); invoke('robot_notify', {id: e.payload.id, title, line: line || '', buttons: e.payload.record ? [t.recordThis, t.dismiss] : null}); });

  // While a meeting is recorded: a red dot and its time under the robot; a click opens the box with Pause and Stop
  const rec = document.getElementById('rec'), recTime = document.getElementById('rec-time');
  let recording = null;
  const {clock} = window.Parts;
  function tick() {
    if (!recording?.on) return;
    recTime.textContent = clock(recording.before + (recording.paused ? 0 : Math.max(0, Date.now() - recording.since) / 1000));
  }
  function recorded(s) {
    // Started from a notification (no robot to show it): one with Stop stays while it records
    if (s.on && s.notify && (!recording?.on || s.mic_only !== recording.mic_only || s.playback_only !== recording.playback_only)) {
      const line = s.mic_only ? t.recordingMicOnlyLine : s.playback_only ? t.recordingPlaybackOnlyLine : t.recordingLine;
      invoke('robot_notify', {id: 'recording', title: t.recording, line, buttons: [t.recordStop]});
    }
    recording = s;
    rec.hidden = !s.on;
    rec.classList.toggle('paused', !!s.paused);
    robot.classList.toggle('recording', !!s.on);
    robot.setAttribute('aria-description', s.on ? (s.paused ? t.recordingPaused : t.recording) : '');
    tick();
  }
  setInterval(tick, 1000);
  listen('recording', e => recorded(e.payload));
  invoke('record_state').then(recorded);
  listen('asks', () => invoke('robot_notify', {id: 'browser', title: window.MachineText.setBrowser, line: window.MachineText.setBrowserHint}));

  robot.addEventListener('pointerdown', e => {
    dragged = asked = false;
    if (e.button !== 0) return;
    press = {x: e.clientX, y: e.clientY};
    robot.setPointerCapture(e.pointerId);
  });
  robot.addEventListener('pointermove', async e => {
    const p = press;
    if (!p || hidden) return; // a hidden one comes back with a click
    if (!dragged) {
      if (Math.hypot(e.clientX - p.x, e.clientY - p.y) < FAR) return;
      dragged = true;
      // True: a picture of it goes along (windows::carry), and the robot itself isn't shown until it is dropped
      if (await invoke('robot_grab', {x: p.x, y: p.y}) && press === p) face.classList.add('carried');
    }
    if (!frame) frame = requestAnimationFrame(() => { frame = 0; if (press === p) invoke('robot_drag'); });
  });
  const up = async () => {
    const was = press && dragged;
    press = null;
    if (!was) return;
    await invoke('robot_drop');
    face.classList.remove('carried');
  };
  robot.addEventListener('pointerup', up);
  robot.addEventListener('pointercancel', up);
  robot.addEventListener('click', () => {
    if (dragged || asked) { dragged = asked = false; return; }
    him.tap();
    invoke('robot_click');
  });
  addEventListener('contextmenu', e => { e.preventDefault(); asked = !!press; press = null; invoke('robot_menu'); });
  robot.addEventListener('keydown', e => { if (e.key === 'F10') { e.preventDefault(); invoke('robot_menu'); } });

  // Dropped on it: the box opens with it
  const {takes, dropped, base64, MAX_FILES, MAX_BYTES} = window.Parts;
  let left;
  const over = on => {
    robot.classList.toggle('over', on);
    clearTimeout(left);
    if (on) left = setTimeout(() => over(false), 1500); // a drag that ended without a word of it
  };
  // Entering a part of it says yes too, not only what comes next: WebKit forgets the yes there, and a drop right then is lost
  for (const on of ['dragenter', 'dragover']) addEventListener(on, e => { if (!takes(e.dataTransfer)) return; e.preventDefault(); e.dataTransfer.dropEffect = 'copy'; over(true); });
  addEventListener('dragleave', e => { if (!e.relatedTarget) over(false); });
  addEventListener('drop', async e => {
    e.preventDefault();
    over(false);
    const {text, files} = dropped(e.dataTransfer), kept = [];
    let error = files.length > MAX_FILES ? 'files' : null;
    for (const f of files.slice(0, MAX_FILES)) {
      if (f.size > MAX_BYTES) { error = 'size'; continue; }
      try { kept.push({name: f.name || 'image.png', kind: f.type, data: await base64(f)}); } catch { error = 'file'; } // a folder
    }
    if (text || kept.length || error) invoke('robot_given', {given: {text, files: kept, error}});
  });

  // The mouse comes to him: he looks at it for a second, and not again for a minute
  let looked = -60000;
  robot.addEventListener('pointerenter', e => {
    if (e.timeStamp - looked < 60000 || !him.look(e)) return;
    looked = e.timeStamp;
    setTimeout(() => him.look(null), 1000);
  });
})();
