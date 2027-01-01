"""His raised hand on Linux, which window.py has on Windows and a Mac: the bubble and the robot as they are on a screen, seen once
the mouse moves, opened in the box, and down again when the Machine gave it to the browser and the phone. Only by linux.sh."""
import shutil
import subprocess
import time

import on_linux as on
from on_linux import App, PORT, need, out, page, png, says, step, until
from standin import Machine

on.fresh()
if shutil.which('xcompmgr'):  # a desktop that shows what is behind a window, as people's do
    subprocess.Popen(['xcompmgr', '-n'])
    on.run('xsetroot', '-solid', '#c9d3c4')
    time.sleep(1)
machine = Machine(PORT)
machine.window = machine.compact = True
app = App(on.sandbox)
up = lambda: page('robot', 'document.querySelector("#robot").classList.contains("hand")')
why = lambda: f': {machine.hands[-2:]} {machine.desks[-2:]} {on.SPEAKS.read_text()[-500:] if on.SPEAKS.exists() else None}'


def offers():
    on.move(60, 500)
    machine.notices = [{'key': f'{time.time_ns():x}', 'id': 'aa02', 'kind': 'hand', 'snooze': []}]
    return until(app.bubble, 45, 0.05)


@step('a Machine')
def _():
    need(until(lambda: app.answers('app'), 60), 'its page answers')
    time.sleep(2)
    page('app', f'void window.__TAURI__.core.invoke("connect", {{address: "http://127.0.0.1:{PORT}"}})')
    need(until(lambda: 'Stand-in dashboard' in says('h1', 'app'), 30), 'the dashboard: ' + says('body', 'app'))
    on.other()
    need(until(app.robot, 15), 'the robot')


@step('it raises its hand')
def _():
    need(offers(), 'its bubble' + why())
    need(until(up, 5) and until(lambda: says('#buttons', 'bubble').split() == ['Show', 'me', 'Later'], 5), says('#panel', 'bubble'))
    time.sleep(1)
    png('raises-its-hand')
    asked = len(machine.hands)
    need(until(lambda: len(machine.hands) > asked, 45), 'another look')
    need(machine.notices and app.bubble(), 'nobody touched the mouse or the keys: the Machine still has it')


@step('someone sees it, and it opens in the box')
def _():
    on.move(64, 504)
    need(until(lambda: not machine.notices, 8), 'seen: it is got' + why())
    page('bubble', 'document.querySelector("#buttons .first").click()')
    need(until(app.card, 15), 'in the box')
    need(until(lambda: page('card', 'location.hash') == '#card=aa02&hand', 10), page('card', 'location.hash'))
    need(until(lambda: not up(), 5) and not app.bubble(), 'its hand is down')
    png('in-the-box')
    page('box', 'document.querySelector("#card-close").click()')
    need(until(lambda: not app.box(), 5), 'the box closes')


@step('nobody sees it')
def _():
    on.other()
    shown = offers()
    machine.notices = []
    need(shown, 'another' + why())
    need(until(lambda: not app.bubble(), 45) and not up(), 'its hand goes down')


app.again('--quit')
until(lambda: not app.pids(), 15)
on.finish()
