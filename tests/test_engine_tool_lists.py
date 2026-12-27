"""What OpenClaw gives each kind of run next to what our own engine gives it, so a tool that is missing here is found by a test
and not by the owner. The to-do's list of OpenClaw comes from a real Gateway too: test_own_loop_eval_openclaw_full.py calls unaccounted()."""
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
from machine.engine import kinds, tools  # noqa: E402
from machine.engine.tools import hand_over  # noqa: E402

DEVICE = 'files on a paired device: not read by a review, a routine or the profile here'
WINDOW = 'shows something in OpenClaw’s own window, where nobody watches this run'
# OpenClaw's tools a run of ours doesn't have by that name, and what it does instead. Never "not built yet" without where it goes
INSTEAD = {
    'preparation': {
        'apply_patch': 'edit', 'view_image': 'read', 'pdf': 'read', 'tool_describe': 'tool_search', 'dispatch_action': 'tool_call', 'wait': 'its scripts are commands here',
        'github_read': 'exec, with gh', 'github_search': 'exec, with gh', 'github_publish': 'exec, with gh', 'github_identity_status': 'exec, with gh',
        'assistant_browser_step': 'browser, with all sure steps in one batch',
        'skills_search': 'its start lists the skills with their files', 'skills_read': 'read', 'skill_library': 'its start lists the skills with their files',
        'message': 'not given to a to-do there either (disableMessageTool)',
        **dict.fromkeys(('ask_user', 'canvas', 'dashboard', 'portal', 'presence', 'terminal', 'theme', 'screen', 'show_widget', 'progress_card', 'session_status', 'intent', 'node_inference',
                         'create_goal', 'get_goal', 'update_goal', 'suggest_task', 'dismiss_task'), WINDOW)},
    'review': dict.fromkeys(('file_fetch', 'dir_list', 'dir_fetch'), DEVICE),
    'profile': dict.fromkeys(('file_fetch', 'dir_list', 'dir_fetch'), DEVICE),
    'skills': dict.fromkeys(('file_fetch', 'dir_list', 'dir_fetch'), DEVICE),
    'routine': {**dict.fromkeys(('file_fetch', 'dir_list', 'dir_fetch'), DEVICE), **dict.fromkeys(('bash', 'exec_command', 'local_shell', 'shell', 'shell_command'), 'other names of exec')}}
# Not ours yet, and nothing hands it over: such a kind goes on for nobody while its line is here. Take it out with the branch that brings the tool
MISSING = {}
# What a Gateway may offer that the one in our tests doesn't: these need a provider, a browser or a device
ELSEWHERE = ('web_search', 'x_search', 'code_execution', 'image_generate', 'music_generate', 'video_generate', 'view_image', 'pdf', 'browser', 'assistant_browser_step', 'computer', 'cron')


def unaccounted(kind, offered):
    """The tools OpenClaw offers this kind of run that ours neither has, nor hands over, nor has a reason to be without."""
    there = {name for names in hand_over.THERE.values() for name in names} if hand_over.NAME in kinds.KINDS[kind].tools else set()
    ours = kinds.KINDS[kind].tools
    return sorted(set(offered) - set(ours) - there - set(INSTEAD[kind]) - MISSING.get(kind, set()))


def offered(body):
    """The names in one request of OpenClaw's: the tools it holds and the ones it lists to be searched for."""
    words = body.get('instructions') or ''
    for item in body.get('input') or []:
        if item.get('role') in ('system', 'developer'):
            content = item.get('content')
            words += '\n' + (content if isinstance(content, str) else '\n'.join(str(part.get('text') or '') for part in content or []))
    listed = words.partition('\nAvailable deferred-schema tools:\n')[2]
    found = re.match(r'(?:- .*\n?)*', listed)[0]
    return {tool.get('name') for tool in body.get('tools') or []} | set(re.findall(r'^- (\w+) \(', found, re.M))


def plugin_list(name):
    """A list of review-recovery.ts, the lists it is made of with it."""
    text = (ROOT / 'openclaw-plugin/review-recovery.ts').read_text()
    body = re.search(rf'^(?:export )?const {name}\b[^=]*= (?:new Set\()?\[(.*?)\]', text, re.M | re.S)[1]
    return {n for n in re.findall(r"'(\w+)'", body)}.union(*(plugin_list(more) for more in re.findall(r'\.\.\.(\w+)', body)))


class Lists(unittest.TestCase):
    def test_reviews_profile_and_routines(self):
        reads = plugin_list('REVIEW_TOOLS')
        self.assertIn('assistant_signals', reads)
        for kind, there in (('review', reads), ('profile', reads), ('routine', reads | plugin_list('ROUTINE_READ_TOOLS'))):
            with self.subTest(kind):
                self.assertEqual(unaccounted(kind, there), [])

    def test_a_to_do(self):
        self.assertEqual(unaccounted('preparation', ELSEWHERE), [])
        self.assertEqual(unaccounted('preparation', ('read', 'brand_new_tool')), ['brand_new_tool'])

    def test_each_kind_is_looked_at(self):
        self.assertEqual(set(INSTEAD) | {'once', *kinds.ALWAYS}, set(kinds.KINDS))  # once: one call with everything in it, no tools there either. ALWAYS: OpenClaw never had these

    def test_what_a_kind_names_is_there(self):
        """A name in a kind that no module has would only be words to the model; and nothing is both ours and missing."""
        for name, kind in kinds.KINDS.items():
            for tool in kind.tools:
                self.assertTrue(tool == '*__*' or any(module.has(tool) for module in tools.MODULES), (name, tool))
            self.assertFalse(set(kind.tools) & (MISSING.get(name, set()) | set(INSTEAD.get(name, ()))), name)


if __name__ == '__main__':
    unittest.main()
