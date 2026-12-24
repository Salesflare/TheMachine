"""A first install one named step at a time, for a program without a terminal, such as an AI client (installer.py).

    ./install.sh --plan [--json]   what is here, what is missing and what each step would run; changes nothing
    ./install.sh --step <name>     runs one step and prints JSON; a step that is done already is left alone

A step is `done`, `todo` (--step does it) or `needs_you` (the person does it: a sign-in, a command in their own terminal, a
choice). A step that ran is `done`, `needs_you` or `failed` (exit code 1, with `fix`). stdout has the JSON alone; what the
installer says along the way goes to stderr. No step asks anything, uses sudo or prints a secret, and answers come from the
same ASSISTANT_* variables as --non-interactive. The steps call what the guided install calls: there is one installer.

`ins` is the installer module: it runs as __main__, so it hands itself over."""
import collections
import contextlib
import io
import json
import os
import shutil
import sys

WINDOWS_ROUTE = ('On Windows, The Machine runs inside WSL2 (Linux), in a window of its own. In PowerShell:\n'
                 '  irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex\n'
                 'See docs/getting-started.md, "Windows".')
NODE_LINK, TAILSCALE_LINK = 'https://nodejs.org', 'https://tailscale.com/download'


def open_dashboard(config_path, call):
    """The end of a first guided install: the dashboard, in this computer's browser when it has one (`assistant open`)."""
    return call([sys.executable, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'cli.py'), '--config', str(config_path), 'open', '--if-browser'])


class Setup:
    """What every step looks at: the installer, its paths and what the prerequisite check found."""

    def __init__(self, ins, paths, args):
        self.ins, self.paths, self.args = ins, paths, args
        local = paths.home / '.local/bin'  # where the openclaw step may have put it, not on this shell's PATH yet
        if not shutil.which('openclaw') and (local / 'openclaw').exists():
            os.environ['PATH'] = os.environ.get('PATH', '') + os.pathsep + str(local)
        self.ok, self.facts = ins.check_prerequisites()

    def config(self):
        return json.loads(self.paths.config.read_text())

    def command(self, step, more=''):
        return f'./install.sh --step {step}{more}' + (' --from-main' if self.args.from_main else '')


def state(name, detail, **more):
    return {'state': name, 'detail': detail, **more}


# ---------------------------------------------------------------- what each step finds

def node_state(s):
    version = s.ins.version_tuple(s.ins.run([s.facts['node'], '--version']).stdout) if s.facts['node'] else None
    new = not s.facts['openclaw'] and not s.facts.get('never')  # an OpenClaw still to install needs its own, newer Node.js, with npm
    floors, want = (s.ins.OPENCLAW_NODE_FLOORS, s.ins.OPENCLAW_NODE_REQUIREMENT) if new else (s.ins.NODE_FLOORS, s.ins.NODE_REQUIREMENT)
    if s.ins.supported_node(version, floors) and (not new or s.ins.npm_beside(s.facts['node'])):
        return state('done', 'Node.js ' + '.'.join(map(str, version)))
    return state('needs_you', f'Install Node.js {want}, with npm.', link=NODE_LINK)


def openclaw_state(s):
    if s.facts['openclaw'] and s.facts['openclaw_package_dir']:
        return state('done', f'OpenClaw {s.facts["openclaw_version"]}')
    if s.facts['openclaw']:
        return state('needs_you', 'OpenClaw is here, but its npm package is not found. Put its installed CLI on your PATH.')
    npm, want = s.ins.npm_beside(s.facts['node']), s.ins.required_openclaw()
    runs = ['npm', *s.ins.openclaw_install_command(npm, want)[1:]] if npm else []
    return state('todo', f'Installs OpenClaw {want}, the agent your Machine runs on, after a check of its checksum.', runs=[' '.join(runs)] if runs else [])


def model_state(s):
    own = state('needs_you', 'Pick a model and sign in to it, in OpenClaw\'s own setup. Say yes to the Gateway as a service.',
                command='openclaw onboard --install-daemon', terminal=True)
    if not s.facts['openclaw']:
        return state('todo', 'Gives OpenClaw a model, once it is installed.')
    if s.ins.models.main_model():
        return state('done', 'OpenClaw is set up with a model.')
    path, found = s.ins.claude_code()
    if not path or not found or found['plan'] == 'free':
        return own
    if not found['signed_in']:
        return state('needs_you', 'Sign in to Claude Code to run your Machine on your Claude plan, or pick another model with'
                     ' `openclaw onboard --install-daemon`.', command='claude auth login', terminal=True)
    if s.ins.onboarding.openclaw_settings():  # set up, without a model: OpenClaw asks for this one in a terminal
        return state('needs_you', 'Let OpenClaw use the Claude Code you are signed in to.', terminal=True,
                     command='openclaw models auth login --provider anthropic --method cli --set-default')
    plan = f'your Claude {found["plan"].capitalize()} plan' if found['plan'] else 'the Claude Code you are signed in to'
    return state('needs_you', f'Let your Machine use {plan}? {s.ins.RISK} Only after the person says yes, run the command.',
                 command=s.command('model', ' --agree'))


def ai_state(s):
    """model_state, on a Machine without OpenClaw."""
    if s.paths.config.exists() and s.ins.own_install.own_ai.chosen(s.config()):
        return state('done', 'Your Machine has an AI.')
    key = 'Or use an Anthropic API key, in your own terminal: assistant ai anthropic'
    path, found = s.ins.claude_code()
    if not path or not found or found['plan'] == 'free':
        return state('needs_you', 'Make an Anthropic API key and give it to your Machine in your own terminal.', link=s.ins.own_install.own_ai.KEYS['anthropic'],
                     command=f'{s.paths.cli} ai anthropic', terminal=True)
    if not found['signed_in']:
        return state('needs_you', 'Sign in to Claude Code to run your Machine on your Claude plan. ' + key, command='claude auth login', terminal=True)
    plan = f'your Claude {found["plan"].capitalize()} plan' if found['plan'] else 'the Claude Code you are signed in to'
    return state('needs_you', f'Let your Machine use {plan}? {s.ins.RISK} Only after the person says yes, run the command. {key}',
                 command=s.command('model', ' --agree'))


def tailscale_state(s):
    if s.paths.config.exists() or all(os.environ.get(s.ins.ENV[key]) for key in ('tailscale_owner', 'dashboard_host')):
        return state('done', 'The dashboard\'s address and login are set.')
    if not s.facts['tailscale']:
        return state('needs_you', 'Install Tailscale here and on your phone, then sign in to it. Your dashboard opens for that login.',
                     link=TAILSCALE_LINK, command='sudo tailscale up', terminal=True)
    found = s.ins.tailscale_identity(s.facts['tailscale'])
    if not found.get('dashboard_host'):
        return state('needs_you', 'Sign in to Tailscale.', command='sudo tailscale up', terminal=True)
    if not found.get('tailscale_owner') and not os.environ.get(s.ins.ENV['tailscale_owner']):
        return state('needs_you', f'This computer is tagged in Tailscale, so set {s.ins.ENV["tailscale_owner"]} to the login on your phone.')
    return state('done', 'Signed in to Tailscale.')


def settings_state(s):
    files = [s.paths.config, s.paths.data / 'api-token', s.paths.data / 'owner-token', s.paths.cli]
    if all(path.exists() for path in files) and not (s.facts.get('never') and not s.ins.engine_release.starts(s.ins.engine_host.program(s.config()))):
        return state('done', f'Your settings are in {s.paths.config}.')
    return state('todo', 'Writes your settings, new keys only you can read, and the `assistant` command. Existing ones stay.',
                 writes=[str(path) for path in files if not path.exists()])


def bridge_state(s):
    if (s.paths.data / s.ins.BRIDGE_WAITING).exists():
        return state('done', 'The bridge goes into OpenClaw by itself once its memory index is done.')
    if s.facts['openclaw'] and s.ins.read_stamp(s.paths.data / 'plugin-installed')[0] == s.ins.plugin_fingerprint(s.facts):
        return state('done', 'OpenClaw has The Machine\'s bridge.')
    return state('todo', 'Puts The Machine\'s bridge into OpenClaw, which may restart its Gateway.',
                 runs=[f'openclaw plugins install --link --force --accept-capabilities {s.ins.ROOT / "openclaw-plugin"}'])


def service_state(s):
    if s.paths.config.exists() and s.paths.unit.exists() and s.ins.health(s.config(), 0):
        return state('done', 'Your Machine runs.')
    if not s.facts['service']:
        return state('needs_you', 'There is no service manager here. Start your Machine yourself and keep it running.',
                     command='python3 assistant.py serve', terminal=True)
    return state('todo', 'Starts your Machine, now and each time you sign in to this computer, with a nightly signed update.',
                 writes=[str(s.paths.unit)])


def pair_state(s):
    if s.paths.config.exists() and not s.ins.unpaired(s.config()):
        return state('done', 'Paired with your account.')
    return state('needs_you', 'Pair it with your account. A page opens: sign in and check the code. Claude, ChatGPT and the phone app'
                 ' then find your Machine.', command=f'{s.paths.cli} pair')


# ---------------------------------------------------------------- what --step runs: None, or (what went wrong, the fix)

def run_openclaw(s):
    npm, want = s.ins.npm_beside(s.facts['node']), s.ins.required_openclaw()
    command = s.ins.openclaw_install_command(npm, want)
    if not s.ins.install_openclaw(npm, command, want, s.ins.onboarding.UI()):
        return 'OpenClaw did not install.', f'npm {" ".join(command[1:])}'


def run_model(s):
    if not s.ins.set_up_on_claude(s.facts['openclaw'], s.ins.onboarding.UI()):
        return 'OpenClaw did not set itself up on Claude Code.', 'openclaw onboard --install-daemon'


def run_ai(s):
    try:
        s.ins.own_install.own_ai.choose(s.config(), 'claude')
    except s.ins.own_install.own_ai.Refused as refused:
        return str(refused), 'claude auth login'


def run_settings(s):
    config = s.ins.setup_config(False, s.facts, s.paths)
    s.ins.setup_secrets(config, s.facts, s.paths)
    s.ins.install_cli(s.paths)
    if s.facts.get('never') and not s.ins.prepare(s.facts, s.paths, True, True, False):
        return 'The part that runs your AI could not be fetched or does not start here.', s.command('settings')


def run_bridge(s):
    fresh = s.ins.read_stamp(s.paths.data / 'plugin-installed')[0] is None
    if not s.ins.prepare(s.facts, s.paths, fresh, True, False):
        return 'The bridge did not go into OpenClaw.', 'openclaw doctor --fix'


def run_service(s):
    config = s.ins.refresh_install_paths(s.config(), s.facts, s.paths)
    started, healthy, _ = s.ins.start_service(config, s.facts, s.paths, True, s.args.health_timeout)
    if not started:
        return 'The service did not start.', s.ins.service.hint('status')
    if not healthy:
        return 'The service started but does not answer yet.', s.ins.service.hint('logs')
    if not (s.args.from_main or os.environ.get('ASSISTANT_FROM_MAIN') == '1'):  # main is no signed release
        s.ins.note_installed()


Step = collections.namedtuple('Step', 'name title look run')
STEPS = (  # in order: each needs the ones before it
    Step('node', 'Node.js', node_state, None),
    Step('openclaw', 'OpenClaw', openclaw_state, run_openclaw),
    Step('model', 'Your AI', model_state, run_model),
    Step('tailscale', 'Tailscale', tailscale_state, None),
    Step('settings', 'Settings and keys', settings_state, run_settings),
    Step('bridge', 'The bridge into OpenClaw', bridge_state, run_bridge),
    Step('service', 'The service', service_state, run_service),
    Step('pair', 'Your account', pair_state, None),
)
NAMES = tuple(step.name for step in STEPS)


def steps_for(facts):
    """Without OpenClaw none of its steps, and the AI comes once there are settings to keep it in."""
    if not facts.get('never'):
        return STEPS
    by = {step.name: step for step in STEPS}
    return (by['node'], by['tailscale'], by['settings'], Step('model', 'Your AI', ai_state, run_ai), by['service'], by['pair'])


def as_root():
    return hasattr(os, 'geteuid') and os.geteuid() == 0


ROOT_REFUSED = 'Run it as your own user, not as root: the service runs as that user.'


def plan(ins, paths, args):
    """--plan: every step as it is now. Reads only."""
    if os.name == 'nt':
        found = {'system': 'windows', 'next': None, 'detail': WINDOWS_ROUTE, 'steps': []}
    else:
        with contextlib.redirect_stdout(io.StringIO()):  # the check's own lines: --dry-run shows them
            setup = Setup(ins, paths, args)
            steps = [{'name': step.name, 'title': step.title, **step.look(setup)} for step in steps_for(setup.facts)]
        for step in steps:
            if step['state'] == 'todo':
                step['command'] = setup.command(step['name'])
        found = {'system': 'macos' if ins.MACOS else 'wsl' if ins.service.wsl() else 'linux',
                 'next': next((step['name'] for step in steps if step['state'] != 'done'), None), 'steps': steps}
        if as_root():
            found['detail'] = ROOT_REFUSED
    if args.json:
        print(json.dumps(found, indent=2))
        return 0
    if found.get('detail'):
        ins.say(found['detail'])
    for step in found['steps']:
        ins.say(f'  {"ok  " if step["state"] == "done" else "you " if step["state"] == "needs_you" else "todo"}  {step["title"]}: {step["detail"]}')
        for line in [step.get('link'), step.get('command')]:
            if line:
                ins.say(f'          {line}')
    return 0


def run_step(ins, paths, args):
    """--step: (exit code, the JSON's contents)."""
    name = args.step
    if as_root():
        return 1, {'step': name, **state('failed', ROOT_REFUSED)}
    setup = Setup(ins, paths, args)
    steps = steps_for(setup.facts)
    if name not in [step.name for step in steps]:
        return 0, {'step': name, **state('done', 'Nothing to do on this Machine.'), 'next': next((s.name for s in steps if s.look(setup)['state'] != 'done'), None)}
    for step in steps:
        found = step.look(setup)
        if step.name == name:
            break
        if found['state'] != 'done':  # each step needs the ones before it
            return 1, {'step': name, **state('failed', f'First: {step.title}. {found["detail"]}', needs=step.name,
                                             fix=found.get('command') or found.get('link') or setup.command(step.name))}
    agreed = name == 'model' and args.agree and found.get('command', '').startswith('./install.sh')
    if found['state'] == 'todo' or agreed:
        problem = step.run(setup)
        if problem:
            return 1, {'step': name, **state('failed', problem[0], fix=problem[1])}
        setup = Setup(ins, paths, args)
        found = step.look(setup)
        if found['state'] != 'done':
            return 1, {'step': name, **state('failed', 'It ran, but it is not done yet. ' + found['detail'], fix=setup.command(name))}
    return 0, {'step': name, **found, 'next': next((s.name for s in steps if s.look(setup)['state'] != 'done'), None)}


def step(ins, paths, args):
    """--step: one step, its JSON on stdout and everything the installer says on stderr."""
    with contextlib.redirect_stdout(sys.stderr):
        try:
            code, found = run_step(ins, paths, args)
        except SystemExit as error:  # the installer's own refusals, in plain words
            code, found = 1, {'step': args.step, **state('failed', str(error))}
        except Exception as error:
            print(f'{type(error).__name__}: {str(error)[:300]}')
            code, found = 1, {'step': args.step, **state('failed', f'It stopped on an unexpected problem ({type(error).__name__}).',
                                                         fix='./install.sh')}
    print(json.dumps(found, indent=2))
    return code


def dry_run(ins, paths):
    """What an install would do here, without writing or starting anything."""
    if os.name == 'nt':
        ins.say(WINDOWS_ROUTE)
        return 0
    ok, facts = ins.check_prerequisites()
    manager = ins.service.manager()
    ins.say(f'\nDry run: nothing written. Service manager: {manager}' + (' (inside WSL2)' if manager == 'systemd' and ins.service.wsl() else ''))
    ins.say(f'  config      {paths.config}' + (' (kept)' if paths.config.exists() else ' (new)'))
    ins.say(f'  data        {paths.data} (mode 700; secrets mode 600)')
    ins.say(f'  CLI         {paths.cli} -> {ins.ROOT / "cli.py"}')
    if not facts.get('never'):
        ins.say(f'  plugin      openclaw plugins install --link --force --accept-capabilities {ins.ROOT / "openclaw-plugin"}')
    if manager == 'none':
        ins.say('  service     none here: start it with `python3 assistant.py serve`')
    else:
        text = ins.agent_text({}, facts, paths.config, paths) if manager == 'launchd' else ins.unit_text({}, facts, paths.config)
        ins.say(f'  service     {paths.unit}:\n' + '\n'.join('    ' + line for line in text.rstrip().splitlines()))
    ins.say('\nReady to install.' if ok else '\nFix the FAIL items above before installing.')
    return 0
