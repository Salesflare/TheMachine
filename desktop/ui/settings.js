// Settings (src/settings.rs). A switch shows what is so: one that didn't work goes back, with why.
(function () {
  'use strict';
  const {core: {invoke}, event: {listen}} = window.__TAURI__;
  const t = window.MachineText, $ = id => document.getElementById(id);
  const names = {'robot-name': t.setRobot, 'robot-hint': t.setRobotHint, 'notify-name': t.setNotify, 'notify-hint': t.setNotifyHint, 'browser-name': t.setBrowser, 'browser-hint': t.setBrowserHint, 'browser-yes': t.setBrowserYes, 'browser-no': t.setBrowserNo, 'login-name': t.setLogin, 'shot-name': t.setShot, 'exit-name': t.setExit, 'exit-hint': t.setExitHint, 'quits-name': t.setClose, keep: t.setKeep, quit: t.setQuit, update: t.setUpdate, signout: t.signOut};
  for (const [id, text] of Object.entries(names)) $(id).textContent = text;
  document.title = t.settings;
  const SETS = ['robot', 'notify', 'login', 'shot', 'exit'];
  const SYSTEM = ['Mac', 'Windows'].find(s => navigator.userAgent.includes(s)) || 'Linux';
  $('shot-hint').textContent = SYSTEM === 'Mac' ? '⌘ ⇧ 9' : 'Ctrl+Shift+9';
  const words = e => (e === 'login' && t.errors.login[SYSTEM]) || t.errors[e] || t.errors.failed;

  async function show() {
    const s = await invoke('settings_state');
    $('robot').checked = s.robot;
    $('notify').checked = s.notify;
    $('notify-row').hidden = s.robot;
    $('notify-hint').textContent = s.blocked ? t.setNotifyBlocked[SYSTEM] : t.setNotifyHint;
    $('notify-hint').classList.toggle('warn', s.blocked);
    $('browser-row').hidden = !s.browser;
    $('login').checked = s.login === 'on';
    $('shot-row').hidden = s.shot === null; // only where a screenshot can be taken
    $('shot').checked = !!s.shot;
    $('exit-row').hidden = s.exit === null; // only where the Machine has it
    $('exit').checked = !!s.exit;
    $('quits').value = s.quits ? '1' : '';
    $('update-name').textContent = t.setVersion.replace('{}', s.version);
    const out = s.out && t.setOut[s.out.how];
    $('update-hint').textContent = s.update ? t.setUpdateHint.replace('{}', () => s.update) : out ? out.replace('{}', () => s.out.version)
      : s.updated ? t.setUpdated : s.stuck ? t.setStuck : '';
    $('update').textContent = s.update ? t.setUpdate : t.setGet;
    $('update').hidden = !s.update && !out;
    $('account').hidden = !s.machine;
    if (s.machine) $('where').textContent = t.signedIn.replace('{}', () => s.here ? t.onThisComputer : new URL(s.machine).host);
  }
  async function set(id, on) {
    $('error').textContent = '';
    for (const x of SETS) $(x).disabled = true;
    try { await invoke('settings_set', {id, on}); } catch (e) { $('error').textContent = words(e); }
    for (const x of SETS) $(x).disabled = false;
    await show();
    $(id).focus();
  }
  for (const id of SETS) $(id).addEventListener('change', () => set(id, $(id).checked));
  const answer = async on => {
    $('error').textContent = '';
    try { await invoke('settings_set', {id: 'browser', on}); } catch (e) { $('error').textContent = words(e); }
    await show();
    if ($('browser-row').hidden) $('robot').focus();
  };
  $('browser-yes').addEventListener('click', () => answer(true));
  $('browser-no').addEventListener('click', () => answer(false));
  $('update').addEventListener('click', async () => {
    $('error').textContent = '';
    $('update').disabled = true;
    const opens = $('update').textContent === t.setGet; // a package's file, in the browser: it stays
    try { await invoke('update_apply'); if (opens) $('update').disabled = false; } catch (e) { $('error').textContent = e === 'recording' ? t.errors.updateRecording : t.errors.update; $('update').disabled = false; }
  });
  // Obsidian (src/vault.rs): a vault Obsidian knows, another folder, or none; the folders left out
  for (const [id, text] of Object.entries({'vault-name': t.setVault, 'vault-skip-name': t.setVaultSkip, 'vault-save': t.setVaultSave})) $(id).textContent = text;
  $('vault-path').placeholder = t.setVaultPath;
  const OTHER = '\u0000other';
  let pending = null; // a vault chosen and not saved yet: its folders to leave out come first, Save starts reading it
  async function showVault() {
    const v = await invoke('vault_state');
    $('vault-box').hidden = !v.there;
    if (!v.there) return;
    const listed = v.vaults.some(x => x.path === v.picked);
    $('vault').replaceChildren(...[{name: t.setVaultNone, path: ''}, ...v.vaults, ...(v.picked && !listed ? [{name: v.picked, path: v.picked}] : []),
      {name: t.setVaultOther, path: OTHER}].map(x => Object.assign(document.createElement('option'), {value: x.path, textContent: x.name})));
    $('vault').value = pending ?? (v.picked || '');
    if (document.activeElement !== $('vault-skip')) $('vault-skip').value = v.skip;
    $('vault-more').hidden = !v.picked && pending == null;
    $('vault-path').hidden = pending !== OTHER;
    $('vault-hint').textContent = v.problem ? (t.errors[v.problem] || v.problem) : v.notes != null ? t.setVaultNotes.replace('{}', v.notes.toLocaleString()) : t.setVaultHint;
    $('vault-hint').classList.toggle('warn', !!v.problem);
  }
  async function saveVault(path) {
    $('error').textContent = '';
    $('vault-save').disabled = $('vault').disabled = true;
    try { await invoke('vault_set', {path: path || null, skip: $('vault-skip').value}); pending = null; } catch (e) { $('error').textContent = words(e); }
    $('vault-save').disabled = $('vault').disabled = false;
    await showVault();
  }
  // None stops reading at once; a vault first shows its folders to leave out, and nothing is read before Save
  $('vault').addEventListener('change', () => {
    const value = $('vault').value;
    if (!value) { pending = null; saveVault(''); return; }
    pending = value;
    $('vault-more').hidden = false;
    $('vault-path').hidden = value !== OTHER;
    (value === OTHER ? $('vault-path') : $('vault-skip')).focus();
  });
  $('vault-save').addEventListener('click', () => saveVault($('vault-path').hidden ? $('vault').value : $('vault-path').value));
  listen('settings', showVault).then(showVault);
  addEventListener('focus', showVault);

  // iMessage (src/imessage.rs): on a Mac only. Until macOS lets it read Messages, a button opens Full Disk Access
  $('imessage-name').textContent = t.setImessage;
  $('imessage-access').textContent = t.setImessageAccess;
  async function showImessage() {
    const m = await invoke('imessage_state');
    $('imessage-box').hidden = !m.there;
    $('imessage').checked = m.on;
    $('imessage-more').hidden = m.problem !== 'imessage_no_access';
    $('imessage-hint').textContent = m.problem ? (t.errors[m.problem] || m.problem) : t.setImessageHint;
    $('imessage-hint').classList.toggle('warn', !!m.problem);
  }
  $('imessage').addEventListener('change', async () => {
    $('error').textContent = '';
    $('imessage').disabled = true;
    try { await invoke('imessage_set', {on: $('imessage').checked}); } catch (e) { $('error').textContent = words(e); }
    $('imessage').disabled = false;
    await showImessage();
  });
  $('imessage-access').addEventListener('click', () => invoke('imessage_access').catch(() => {}));
  listen('settings', showImessage).then(showImessage);
  addEventListener('focus', showImessage); // Full Disk Access may have been given meanwhile
  $('quits').addEventListener('change', () => set('quits', !!$('quits').value));
  $('signout').addEventListener('click', async () => { await invoke('menu_item', {id: 'signout'}); });
  const fit = () => invoke('settings_fit', {height: Math.ceil($('panel').getBoundingClientRect().height)});
  listen('settings', show).then(show).then(() => { fit(); new ResizeObserver(fit).observe($('panel')); }); // that one may wait until it is shown
  addEventListener('focus', show); // the system's own switches may have changed
  addEventListener('contextmenu', e => e.preventDefault());
})();
